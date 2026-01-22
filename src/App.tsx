import React from "react";

const App: React.FC = () => {
  return (
    <div style={{
      minHeight: "100vh",
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      justifyContent: "center",
      background: "#020817",
      color: "#e5e7eb",
      fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    }}>
      <h1 style={{ fontSize: "2.5rem", marginBottom: "1rem" }}>
        BizNexus AI – działa! 🚀
      </h1>
      <p style={{ maxWidth: 640, textAlign: "center", lineHeight: 1.6 }}>
        Jeśli widzisz ten ekran, frontend ładuje się poprawnie.
        Możesz teraz podmienić zawartość komponentu <code>App.tsx</code> na swój właściwy UI.
      </p>
    </div>
  );
};

export default App;
