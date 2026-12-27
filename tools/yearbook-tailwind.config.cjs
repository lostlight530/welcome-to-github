// The original Yearbook theme, compiled only for the historical Yearbook route.
module.exports = {
  content: { relative: true, files: ["../public/yearbook/index.html", "../public/yearbook/src/scripts/translations.js"] },
  theme: {
    extend: {
      colors: {
        "google-blue": "#4285F4",
        "google-red": "#EA4335",
        "google-yellow": "#FBBC05",
        "google-green": "#34A853",
        "dark-bg": "#0B0F1A",
        "card-bg": "#161E2E",
        "soft-line": "rgba(255,255,255,0.08)"
      },
      fontFamily: {
        sans: ["Inter", "sans-serif"]
      },
      boxShadow: {
        glow: "0 10px 30px -10px rgba(66, 133, 244, 0.35)"
      }
    }
  }
};
