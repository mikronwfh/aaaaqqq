import os
import shutil
import subprocess
import textwrap

def run_cmd(cmd):
    print(f"  > Wykonuję: {cmd}")
    result = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    return result

def clean_and_fix_files():
    print("\n🛠️ KROK 1: Naprawa plików pod kątem Vercel...")
    
    # Tworzymy strukturę src
    os.makedirs("src", exist_ok=True)
    
    # Lista folderów do przeniesienia
    folders = ["components", "services", "hooks", "utils", "assets", "styles"]
    for folder in folders:
        if os.path.exists(folder):
            dest = os.path.join("src", folder)
            if os.path.exists(dest): 
                shutil.rmtree(dest)
            shutil.copytree(folder, dest)
            print(f"    ✅ Folder '{folder}' zsynchronizowany")

    # public zostaje w rootu (nie w src!)
    if not os.path.exists("public"):
        os.makedirs("public", exist_ok=True)

    # Przenoszenie kluczowych plików kodu
    files = ["App.tsx", "index.tsx", "types.ts", "main.tsx"]
    for f in files:
        if os.path.exists(f):
            shutil.copy2(f, os.path.join("src", f))
            print(f"    ✅ Plik '{f}' zsynchronizowany")

    # index.css może być w src albo w rootu
    if os.path.exists("index.css"):
        shutil.copy2("index.css", os.path.join("src", "index.css"))

    # --- POPRAWKA BIAŁEJ STRONY ---
    
    # 1. vite.config.ts z poprawną konfiguracją
    with open("vite.config.ts", "w", encoding="utf-8") as f:
        f.write('''import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  base: "/",
  build: { 
    outDir: "dist",
    emptyOutDir: true
  }
});
''')
    print("    ✅ Utworzono vite.config.ts")

    # 2. Naprawa index.html
    entry_file = "main.tsx"
    if os.path.exists("src/main.tsx"):
        entry_file = "main.tsx"
    elif os.path.exists("src/index.tsx"):
        entry_file = "index.tsx"
    
    html_content = f'''<!DOCTYPE html>
<html lang="pl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>BizNexus AI</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/{entry_file}"></script>
  </body>
</html>
'''
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"    ✅ index.html naprawiony (entry: /src/{entry_file})")

    # 3. Upewniamy się że punkt wejścia istnieje
    if not os.path.exists(f"src/{entry_file}"):
        # Tworzymy podstawowy main.tsx jeśli go brakuje
        with open(f"src/{entry_file}", "w", encoding="utf-8") as f:
            f.write('''import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
''')
        print(f"    ⚠️ Utworzono brakujący {entry_file}")

    # 4. App.tsx - ten który pokazał się na stronie!
    with open("src/App.tsx", "w", encoding="utf-8") as f:
        f.write('''import React from "react";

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
''')
    print("    ✅ src/App.tsx gotowy (testowy ekran)")

    # 5. index.css
    if not os.path.exists("src/index.css"):
        with open("src/index.css", "w", encoding="utf-8") as f:
            f.write('''* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
body {
  background-color: #020817;
  color: #e5e7eb;
}
''')
        print("    ✅ Utworzono podstawowy src/index.css")

    # 6. package.json
    with open("package.json", "w", encoding="utf-8") as f:
        f.write('''{
  "name": "biznexus-ai",
  "version": "0.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@types/react": "^18.3.3",
    "@types/react-dom": "^18.3.0",
    "@vitejs/plugin-react": "^4.3.4",
    "typescript": "^5.6.3",
    "vite": "^6.4.1"
  }
}
''')
    print("    ✅ package.json gotowy")

    # 7. tsconfig.json
    with open("tsconfig.json", "w", encoding="utf-8") as f:
        f.write('''{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": false
  },
  "include": ["src"]
}
''')
    print("    ✅ tsconfig.json gotowy")

def setup_git_and_deploy():
    print("\n🚀 KROK 2: Wysyłka do GitHub...")
    repo_name = input("Podaj NOWĄ nazwę repozytorium: ").strip()
    if not repo_name: 
        print("❌ Brak nazwy repozytorium!")
        return

    # Usuwanie starego .git
    if os.path.exists(".git"):
        run_cmd("attrib -h -r -s .git /s /d")
        run_cmd("rd /s /q .git")
    
    run_cmd("git init")
    run_cmd("git add .")
    run_cmd('git commit -m "Working setup - displayed on Vercel"')
    run_cmd("git branch -M main")

    print(f"📦 Tworzę repozytorium '{repo_name}'...")
    create_result = run_cmd(f"gh repo create {repo_name} --public")
    
    if create_result.returncode != 0:
        print(f"❌ Błąd tworzenia repo: {create_result.stderr}")
        return
    
    whoami_result = run_cmd("gh api user -q .login")
    whoami = whoami_result.stdout.strip()
    
    if not whoami:
        print("❌ Nie można pobrać nazwy użytkownika GitHub")
        return
    
    run_cmd(f"git remote add origin https://github.com/{whoami}/{repo_name}.git")
    
    print("📤 Wysyłam kod...")
    result = run_cmd("git push -u origin main --force")

    if result.returncode == 0:
        print(f"\n✅ GOTOWE! Sprawdź teraz Vercel: https://github.com/{whoami}/{repo_name}")
    else:
        print(f"\n❌ Błąd Git: {result.stderr}")

if __name__ == "__main__":
    clean_and_fix_files()
    setup_git_and_deploy()
    input("\nNaciśnij Enter, aby zakończyć...")
