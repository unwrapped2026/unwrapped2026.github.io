// Apple Vision OCR CLI: vision_ocr <accurate|fast> <correction 0|1> <out.json> img1 img2 ...
// Prints JSON {file: {ms, lines:[{t, x, y, w, h, c}]}} (normalized coords, origin top-left).
import Foundation
import Vision
import ImageIO

let args = CommandLine.arguments
let level = args[1] == "fast" ? VNRequestTextRecognitionLevel.fast : .accurate
let correction = args[2] == "1"
let outPath = args[3]
var result: [String: Any] = [:]

if args.count > 4 && args[4] == "--langs" {
    let r = VNRecognizeTextRequest(); r.recognitionLevel = level
    print((try? r.supportedRecognitionLanguages()) ?? [])
    exit(0)
}

for path in args.dropFirst(4) {
    let url = URL(fileURLWithPath: path)
    guard let src = CGImageSourceCreateWithURL(url as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = level
    req.usesLanguageCorrection = correction
    req.recognitionLanguages = ["de-DE", "en-US"]
    let t0 = Date()
    let handler = VNImageRequestHandler(cgImage: img, options: [:])
    try? handler.perform([req])
    let ms = Date().timeIntervalSince(t0) * 1000
    var lines: [[String: Any]] = []
    for o in req.results ?? [] {
        guard let c = o.topCandidates(1).first else { continue }
        let b = o.boundingBox
        lines.append(["t": c.string, "x": b.minX, "y": 1 - b.maxY, "w": b.width, "h": b.height, "c": c.confidence])
    }
    result[url.lastPathComponent] = ["ms": ms, "lines": lines]
}
let data = try! JSONSerialization.data(withJSONObject: result, options: [.prettyPrinted, .sortedKeys])
try! data.write(to: URL(fileURLWithPath: outPath))
print("wrote \(result.count) results")
