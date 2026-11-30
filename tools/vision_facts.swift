// Apple Vision facts for local image files (on-device; nothing leaves the Mac).
//   swift tools/vision_facts.swift <image> [<image> …]   → one JSON object per line
// Per image: horizon angle (degrees, Vision convention: counter-clockwise positive), people boxes, face boxes.
// Boxes are normalized [x, y, w, h] with a TOP-left origin (converted from Vision's bottom-left).
import Foundation
import Vision
import CoreGraphics
import ImageIO

func topLeft(_ r: CGRect) -> [Double] {
  [Double(r.origin.x), Double(1 - r.origin.y - r.size.height), Double(r.size.width), Double(r.size.height)].map { ($0 * 10000).rounded() / 10000 }
}

for path in CommandLine.arguments.dropFirst() {
  var out: [String: Any] = ["path": path]
  guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
        let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else {
    out["error"] = "unreadable"
    print(String(data: try! JSONSerialization.data(withJSONObject: out), encoding: .utf8)!)
    continue
  }
  let horizon = VNDetectHorizonRequest()
  let humans = VNDetectHumanRectanglesRequest()
  humans.upperBodyOnly = false
  let faces = VNDetectFaceRectanglesRequest()
  let handler = VNImageRequestHandler(cgImage: img, options: [:])
  do {
    try handler.perform([horizon, humans, faces])
  } catch {
    out["error"] = "\(error)"
  }
  if let h = horizon.results?.first {
    out["horizon_deg"] = (Double(h.angle) * 180 / .pi * 100).rounded() / 100
    out["horizon_conf"] = Double(h.confidence)
  }
  var people: [[String: Any]] = (humans.results ?? []).map { ["box": topLeft($0.boundingBox), "conf": (Double($0.confidence) * 100).rounded() / 100, "tile": false] }
  // small figures: re-run people detection on overlapping 3×3 tiles, each enlarged (thumbnails are ~1024px)
  let W = CGFloat(img.width), H = CGFloat(img.height)
  let tw = W / 2.2, th = H / 2.2
  for i in 0..<3 { for j in 0..<3 {
    let rect = CGRect(x: min(W - tw, CGFloat(i) * (W - tw) / 2), y: min(H - th, CGFloat(j) * (H - th) / 2), width: tw, height: th).integral
    guard let crop = img.cropping(to: rect) else { continue }
    let scale: CGFloat = 2.5
    let cw = Int(rect.width * scale), ch = Int(rect.height * scale)
    guard let ctx = CGContext(data: nil, width: cw, height: ch, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { continue }
    ctx.interpolationQuality = .high
    ctx.draw(crop, in: CGRect(x: 0, y: 0, width: cw, height: ch))
    guard let big = ctx.makeImage() else { continue }
    let req = VNDetectHumanRectanglesRequest(); req.upperBodyOnly = false
    try? VNImageRequestHandler(cgImage: big, options: [:]).perform([req])
    for r in req.results ?? [] {
      // tile box (bottom-left origin within the crop) → whole-image top-left normalized box
      let b = r.boundingBox
      let x = (rect.minX + b.minX * rect.width) / W
      let yTop = (rect.minY + (1 - b.maxY) * rect.height) / H
      let bw: CGFloat = b.width * rect.width / W
      let bh: CGFloat = b.height * rect.height / H
      let box: [Double] = [Double(x), Double(yTop), Double(bw), Double(bh)].map { ($0 * 10000).rounded() / 10000 }
      let conf: Double = (Double(r.confidence) * 100).rounded() / 100
      people.append(["box": box, "conf": conf, "tile": true])
    }
  } }
  out["people"] = people
  out["faces"] = (faces.results ?? []).map { ["box": topLeft($0.boundingBox), "conf": (Double($0.confidence) * 100).rounded() / 100] }
  print(String(data: try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys]), encoding: .utf8)!)
}
