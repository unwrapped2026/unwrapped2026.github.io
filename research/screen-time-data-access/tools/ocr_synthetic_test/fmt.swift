import Foundation
let secs: TimeInterval = 4*3600 + 15*60
for loc in ["en_US","en_GB","de_DE","de_AT"] {
  var out = "\(loc):"
  for (name, style) in [("abbreviated", DateComponentsFormatter.UnitsStyle.abbreviated), ("brief", .brief), ("short", .short), ("full", .full)] {
    let f = DateComponentsFormatter(); f.allowedUnits = [.hour, .minute]; f.unitsStyle = style
    var cal = Calendar.current; cal.locale = Locale(identifier: loc); f.calendar = cal
    out += " | \(name)=\(f.string(from: secs)!)"
  }
  let d = Duration.seconds(Int64(secs))
  out += " | Duration.narrow=\(d.formatted(.units(allowed: [.hours,.minutes], width: .narrow).locale(Locale(identifier: loc))))"
  out += " | Duration.abbrev=\(d.formatted(.units(allowed: [.hours,.minutes], width: .abbreviated).locale(Locale(identifier: loc))))"
  out += " | Duration.condensedAbbrev=\(d.formatted(.units(allowed: [.hours,.minutes], width: .condensedAbbreviated).locale(Locale(identifier: loc))))"
  print(out)
}
