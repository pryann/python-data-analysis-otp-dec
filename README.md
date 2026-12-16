# Python adatelemzés – környezet beállítása

## 1. VS Code bővítmények

| Bővítmény            | Mire való                     |
| -------------------- | ----------------------------- |
| Python               | Python nyelvi támogatás       |
| Ruff                 | Linter és formázó             |
| Code Runner          | Kód futtatása egy kattintással |
| Material Icon Theme  | Fájlikonok                    |
| DotENV               | .env fileok színezése         |

## 2. VS Code beállítások

| Beállítás                                | Érték |
| ---------------------------------------- | ----- |
| `editor.formatOnSave`                    | be    |
| `files.eol`                              | `\n`  |
| `code-runner.clearPreviousOutput`        | be    |
| `code-runner.showExecutionMessage`       | ki    |
| `python.analysis.autoImportCompletions`  | be    |

Ugyanez `settings.json`-ban:

```json
{
  "editor.formatOnSave": true,
  "files.eol": "\n",
  "code-runner.clearPreviousOutput": true,
  "code-runner.showExecutionMessage": false,
  "python.analysis.autoImportCompletions": true
}
```

Automatikus mentés: **File → Auto Save** bekapcsolva.

## 3. Virtuális környezet

### 3.1 Létrehozás

```powershell
python -m venv venv
```

### 3.2 Szkriptfuttatás engedélyezése (egyszer kell)

Rendszergazdaként megnyitott PowerShellben:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Unrestricted
```

Utána indítsd újra a VS Code-ot.

### 3.3 Aktiválás

A VS Code termináljában:

```powershell
.\venv\Scripts\activate
```

## 4. Függőségek telepítése

Aktivált környezetben:

```powershell
pip install openpyxl
```

pip freeze > requirements.txt

pip install -r requirements.txt

Soha nem verziózzuk
.gitignore: venv