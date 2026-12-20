// The Manhattan Project — DoomsdayClock — Watchmen Yellow & Blood-Splatter Smile Pin Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Leaves the center and right comic-panel wallpaper art completely unobstructed
// while anchoring a CarbonOLED (#050507) Watchmen telemetry rail along the
// bottom-left featuring a Canvas-drawn 11:55 Doomsday Clock / blood-stained
// smiley pin emblem, bold Watchmen Yellow (#FFE600) clock, Dr. Manhattan Blue
// (#00BFFF) telemetry spine, and sparse Comedian Blood Red (#C8102E) accents.
// Edit here or with:
//   omarchy-shell lock editDesign my-doomsdayclock
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 3

  readonly property int marginX: Math.round(Math.max(48, width * 0.048))
  readonly property int marginY: Math.round(Math.max(44, height * 0.056))
  readonly property int hudWidth: Math.min(448, Math.round(width * 0.31))

  // The Manhattan Project — CarbonOLED Watchmen Palette
  readonly property color oledBlack: "#000000"
  readonly property color canvasBg: "#050507"
  readonly property color panelShadow: "#0d0e12"
  readonly property color raisedSlate: "#161a24"
  readonly property color manhattanBlue: "#00bfff"
  readonly property color manhattanBright: "#29d3ff"
  readonly property color watchmenYellow: "#ffe600"
  readonly property color watchmenGold: "#f5d000"
  readonly property color comedianRed: "#c8102e"
  readonly property color brightCrimson: "#ff4550"
  readonly property color inkWhite: "#e6ebf0"
  readonly property color brightInk: "#f4f8fc"
  readonly property color mutedSlate: "#7c8594"

  readonly property color panelSurface: Qt.rgba(5 / 255, 5 / 255, 7 / 255, 0.90)
  readonly property color inputFill: Qt.rgba(13 / 255, 14 / 255, 18 / 255, 0.96)
  readonly property color softShadow: Qt.rgba(0, 0, 0, 0.86)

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
    blur: 0.03
    dim: 0.14
    contrast: 0.05
    vignette: true
    vignetteTop: 0.22
    vignetteMiddle: 0.04
    vignetteBottom: 0.36
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Bottom-Left Watchmen Doomsday Clock & Smiley Pin Telemetry Rail
  Rectangle {
    id: hudCard
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.hudWidth
    height: hudCol.implicitHeight + 46
    radius: 3
    color: lock.panelSurface
    border.width: 1
    border.color: lock.raisedSlate

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.82
      shadowVerticalOffset: 10
    }

    // Left 4px Watchmen vertical spine (Yellow -> Blue -> Sparse Blood Red)
    Column {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 4
      spacing: 0

      Rectangle { width: 4; height: parent.height * 0.56; color: lock.watchmenYellow }
      Rectangle { width: 4; height: parent.height * 0.32; color: lock.manhattanBlue }
      Rectangle { width: 4; height: parent.height * 0.12; color: lock.comedianRed }
    }

    Column {
      id: hudCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 24
      anchors.rightMargin: 22
      spacing: 11

      // Header row with Watchmen Smiley Pin + 11:55 Doomsday Emblem
      Row {
        visible: !lock.hideTime
        spacing: 12

        // Canvas-drawn Watchmen Yellow Smiley Pin / 11:55 Clock Badge with sparse Blood Splatter
        Canvas {
          id: pinCanvas
          width: 42
          height: 42
          anchors.verticalCenter: parent.verticalCenter
          onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            var cx = 21, cy = 21, r = 18

            // Yellow smiley pin disc
            ctx.fillStyle = "#ffe600"
            ctx.beginPath()
            ctx.arc(cx, cy, r, 0, Math.PI * 2)
            ctx.fill()

            ctx.strokeStyle = "#000000"
            ctx.lineWidth = 2.0
            ctx.stroke()

            // Classic smiley eyes & arc
            ctx.fillStyle = "#050507"
            ctx.beginPath()
            ctx.ellipse(cx - 5.5, cy - 4.5, 2.2, 4.0, 0, 0, Math.PI * 2)
            ctx.fill()
            ctx.beginPath()
            ctx.ellipse(cx + 5.5, cy - 4.5, 2.2, 4.0, 0, 0, Math.PI * 2)
            ctx.fill()

            ctx.strokeStyle = "#050507"
            ctx.lineWidth = 2.0
            ctx.beginPath()
            ctx.arc(cx, cy + 1.5, 9.5, 0.20 * Math.PI, 0.80 * Math.PI)
            ctx.stroke()

            // Subtle Comedian Blood Red (#C8102E) diagonal splatter streak over upper-left (11:55)
            ctx.strokeStyle = "#c8102e"
            ctx.lineWidth = 3.2
            ctx.lineCap = "round"
            ctx.beginPath()
            ctx.moveTo(cx - 11.5, cy - 11.5)
            ctx.lineTo(cx - 4.0, cy - 2.8)
            ctx.stroke()
            ctx.fillStyle = "#c8102e"
            ctx.beginPath()
            ctx.arc(cx - 8.5, cy - 8.5, 2.3, 0, Math.PI * 2)
            ctx.fill()
          }
        }

        Column {
          anchors.verticalCenter: parent.verticalCenter
          spacing: 2

          Text {
            text: lock.fingerprintConfigured
              ? lock.fingerprintHint(lock.tr("BIOMETRIC VERIFIED")).toUpperCase()
              : "DOOMSDAY CLOCK  //  11:55 PM"
            textFormat: Text.PlainText
            color: lock.watchmenYellow
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.74)
            font.weight: Font.Bold
            font.letterSpacing: 2.2
          }

          Text {
            text: "THE MANHATTAN PROJECT  •  WATCHMEN"
            textFormat: Text.PlainText
            color: lock.manhattanBlue
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.68)
            font.weight: Font.Medium
            font.letterSpacing: 1.8
          }
        }
      }

      // Bold Watchmen Yellow corner clock
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.watchmenYellow
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.2)
        font.weight: Font.Bold
        font.letterSpacing: 3
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.92
      }

      // Date + Weather readout
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("ddd") + "  •  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.inkWhite
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.82)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.manhattanBright
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.76)
          font.weight: Font.Medium
          font.letterSpacing: 1.6
        }
      }

      // Passcode input
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 44
        radius: 3
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("WHO WATCHES // PASSCODE")
        color: lock.inputFill
        textColor: lock.watchmenYellow
        mutedColor: lock.mutedSlate
        accentColor: lock.manhattanBlue
        errorColor: lock.brightCrimson
        outlineColor: lock.activeInput ? lock.watchmenYellow : lock.raisedSlate
        outlineErrorColor: lock.comedianRed
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.brightInk : lock.watchmenYellow
      }

      // Footer telemetry
      Text {
        opacity: lock.snapshotMode ? 0 : 0.86
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "ALERT: 1 FAILED ATTEMPT" : "ALERT: %1 FAILED ATTEMPTS").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  •  FIVE MINUTES TO MIDNIGHT")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.mutedSlate
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.72)
        font.weight: Font.Medium
        font.letterSpacing: 1.8
      }
    }
  }
}
