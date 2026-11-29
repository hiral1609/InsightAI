# Contributing to InsightAI

Thank you for contributing to **InsightAI ? AI-Powered Business Intelligence Platform**.

## Team Branching Workflow

1. **Clone the repository**
   ```bash
   git clone https://github.com/hiral1609/InsightAI.git
   cd InsightAI
   ```
2. **Configure your own Git identity**
   ```bash
   git config user.name "Your Name"
   git config user.email "your-email@example.com"
   ```
3. **Create a feature branch from `main`**
   - `feat/<feature-name>` for new features (e.g., `feat/forecast-export`)
   - `fix/<bug-name>` for bug fixes
   - `docs/<topic>` for documentation updates
4. **Run checks before committing**
   - Backend: `cd backend && ruff check app tests && pytest -v`
   - Frontend: `cd frontend && npm test && npm run build`
5. **Open a Pull Request** against `main` using the PR template.
