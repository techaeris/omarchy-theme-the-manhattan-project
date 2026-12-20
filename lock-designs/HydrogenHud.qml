// The Manhattan Project — HydrogenHud — Dr. Manhattan Atomic Emblem HUD Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features the active Manhattan Project comic-panel wallpaper beneath a deep
// CarbonOLED (#050507) scrim, a centered Dr. Manhattan Blue (#00BFFF / #29D3FF)
// hydrogen-atom orbital emblem & clock readout, Watchmen Yellow (#FFE600)
// telemetry accents, live weather, and sparse Comedian Blood Red (#C8102E)
// breach alerts.
// Edit here or with:
//   omarchy-shell lock editDesign my-hydrogenhud
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 4

  // The Manhattan Project — CarbonOLED Watchmen Palette
  readonly property color oledBlack: "#000000"
  readonly property color canvasBg: "#050507"
  readonly property color panelShadow: "#0d0e12"
  readonly property color raisedSlate: "#161a24"
  readonly property color manhattanBlue: "#00bfff"
  readonly property color manhattanBright: "#29d3ff"
  readonly property color watchmenYellow: "#ffe600"
  readonly property color comedianRed: "#c8102e"
  readonly property color brightCrimson: "#ff4550"
  readonly property color inkWhite: "#e6ebf0"
  readonly property color brightInk: "#f4f8fc"
  readonly property color mutedSlate: "#7c8594"

  readonly property color cardSurface: Qt.rgba(5 / 255, 5 / 255, 7 / 255, 0.90)
  readonly property color inputFill: Qt.rgba(13 / 255, 14 / 255, 18 / 255, 0.95)
  readonly property color softShadow: Qt.rgba(0, 0, 0, 0.88)

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Space Grotesk", "Commissioner", "Inter", "Adwaita Sans", "DejaVu Sans"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "sans-serif"
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Manhattan Project Comic-Panel Wallpaper
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.05
    dim: 0.24
    contrast: 0.06
    vignette: true
    vignetteTop: 0.36
    vignetteMiddle: 0.08
    vignetteBottom: 0.44
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered CarbonOLED Atomic HUD Plaque with Hydrogen Emblem
  Rectangle {
    id: centerPlaque
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(32, Math.min(68, lock.height * 0.052)))
    width: Math.max(clockCol.implicitWidth + 196, 640)
    height: clockCol.implicitHeight + 112
    radius: 4
    color: lock.cardSurface
    border.width: 2
    border.color: lock.raisedSlate
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.85
      shadowVerticalOffset: 12
    }

    // Hydrogen Atom orbital diagram + Dr. Manhattan Blue corner brackets
    Canvas {
      id: hydrogenCanvas
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)

        // Dr. Manhattan Blue (#00BFFF) precision corner brackets
        var m = 10
        var L = 30
        ctx.strokeStyle = "#00bfff"
        ctx.lineWidth = 2.2
        ctx.beginPath()
        ctx.moveTo(m, m + L); ctx.lineTo(m, m); ctx.lineTo(m + L, m)
        ctx.moveTo(width - m - L, m); ctx.lineTo(width - m, m); ctx.lineTo(width - m, m + L)
        ctx.moveTo(m, height - m - L); ctx.lineTo(m, height - m); ctx.lineTo(m + L, height - m)
        ctx.moveTo(width - m - L, height - m); ctx.lineTo(width - m, height - m); ctx.lineTo(width - m, height - m - L)
        ctx.stroke()

        // Watchmen Yellow top/bottom telemetry hairlines
        ctx.strokeStyle = "rgba(255, 230, 0, 0.55)"
        ctx.lineWidth = 1.2
        ctx.beginPath()
        ctx.moveTo(m + L + 14, m); ctx.lineTo(width - m - L - 14, m)
        ctx.moveTo(m + L + 14, height - m); ctx.lineTo(width - m - L - 14, height - m)
        ctx.stroke()

        // Centered Hydrogen Atom emblem behind clock (Dr. Manhattan forehead sigil)
        var cx = width / 2
        var cy = height / 2
        var r = Math.min(width, height) * 0.43

        // Outer reference crosshair
        ctx.strokeStyle = "rgba(124, 133, 148, 0.14)"
        ctx.lineWidth = 1.0
        ctx.beginPath()
        ctx.moveTo(cx - r * 1.28, cy); ctx.lineTo(cx + r * 1.28, cy)
        ctx.moveTo(cx, cy - r * 1.15); ctx.lineTo(cx, cy + r * 1.15)
        ctx.stroke()

        // Primary Hydrogen orbital ring
        ctx.strokeStyle = "rgba(0, 191, 255, 0.24)"
        ctx.lineWidth = 2.4
        ctx.beginPath()
        ctx.arc(cx, cy, r, 0, Math.PI * 2)
        ctx.stroke()

        // Inner sub-orbital ring
        ctx.strokeStyle = "rgba(41, 211, 255, 0.14)"
        ctx.lineWidth = 1.2
        ctx.beginPath()
        ctx.arc(cx, cy, r * 0.56, 0, Math.PI * 2)
        ctx.stroke()

        // Nucleus dot
        ctx.fillStyle = "rgba(0, 191, 255, 0.22)"
        ctx.beginPath()
        ctx.arc(cx, cy, 10, 0, Math.PI * 2)
        ctx.fill()

        // Top electron bead
        ctx.fillStyle = "#29d3ff"
        ctx.beginPath()
        ctx.arc(cx, cy - r, 5.5, 0, Math.PI * 2)
        ctx.fill()
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: "⊙  THE MANHATTAN PROJECT  //  INTRINSIC FIELD HUD  ⊙"
        textFormat: Text.PlainText
        color: lock.manhattanBright
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.74)
        font.weight: Font.Bold
        font.letterSpacing: 3.2
      }

      // Primary Dr. Manhattan Blue (#00BFFF) Atomic Clock
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Item {
          width: hhText.implicitWidth
          height: hhText.implicitHeight

          Text {
            x: 0; y: 2
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.manhattanBlue
            opacity: 0.32
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            id: hhText
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.brightInk
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.manhattanBlue
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 6.2)
          font.weight: Font.Bold
          anchors.verticalCenter: parent.verticalCenter
          anchors.verticalCenterOffset: -6
        }

        Item {
          width: mmText.implicitWidth
          height: mmText.implicitHeight

          Text {
            x: 0; y: 2
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.manhattanBlue
            opacity: 0.32
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            id: mmText
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.manhattanBlue
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
        }
      }

      // Dr. Manhattan Blue -> Watchmen Yellow -> Sparse Blood Red Divider
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 6

        Rectangle { width: 88; height: 2; color: lock.manhattanBlue }
        Rectangle { width: 64; height: 2; color: lock.watchmenYellow }
        Rectangle { width: 18; height: 2; color: lock.comedianRed }
      }

      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 4
        text: (lock.date("dddd") + "  //  " + lock.date("MMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.inkWhite
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Medium
        font.letterSpacing: 2.6
      }

      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.watchmenYellow
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Medium
        font.letterSpacing: 2.0
      }
    }
  }

  // 3. Passcode Field & Intrinsic Field Status
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.22)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 376
      height: 48
      radius: 4
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("INTRINSIC FIELD PASSCODE")
      color: lock.inputFill
      textColor: lock.manhattanBright
      mutedColor: lock.mutedSlate
      accentColor: lock.watchmenYellow
      errorColor: lock.brightCrimson
      outlineColor: lock.activeInput ? lock.manhattanBlue : lock.raisedSlate
      outlineErrorColor: lock.comedianRed
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.brightInk : lock.manhattanBright
    }

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 0.90
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "CONTAINMENT ALERT: 1 FAILED ATTEMPT" : "CONTAINMENT ALERT: %1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  NOTHING EVER ENDS")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.mutedSlate
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.74)
      font.weight: Font.Medium
      font.letterSpacing: 2.2
    }
  }
}
