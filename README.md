# DevOps Calculator
Flask webes számológép, Docker és GitHub Actions CI/CD.

## Helyi futtatás
Python 3.12 ajánlott. `python -m pip install -r requirements.txt -r requirements-dev.txt`, majd `python -m pytest -v` és `python app.py`. Böngésző: http://localhost:8000.

## GitHub
Hozz létre egy üres repositoryt, majd a projekt gyökerében futtasd: `git init`, `git add .`, `git commit -m "Initial calculator project"`, `git branch -M main`, `git remote add origin <repository URL>`, `git push -u origin main`. Az Actions fülön ellenőrizd a futást. A sikeres futás Artifacts részéből töltsd le a calculator-image csomagot.

## Docker
`docker build -t calculator .` majd `docker run --rm -p 8000:8000 calculator`.
A letöltött TAR betöltése: `docker load -i calculator.tar`, majd a kiírt image névvel és taggel indítható.

## Sandbox
A workflow buildeli, teszteli, exportálja és elindítja ugyanazt a Docker image-et, majd HTTP-kérésekkel ellenőrzi. A runner ideiglenes: a job végén megszűnik, nem publikus tárhely. A tényleges GitHub-futás eredménye még ellenőrizendő.
