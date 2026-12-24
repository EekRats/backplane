# Backplane
![Logo](backplane/static/logo.png)

## About

Backplane keeps track of my old computer hardware: parts, the systems they're in, and any manuals or files that go with them. It's a Flask app with a SQLite database.

- Add, edit, search and filter components
- Assign components to systems
- Tags
- Part IDs are filled in for you
- Upload files for each component or system
- QR code labels
- Export to CSV or JSON

It has no login, so only run it on a network you trust.

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/EekRats/backplane.git
cd backplane
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python3 run.py
```

### 5. Navigate to 127.0.0.1:5000

---

## Configuration

All configuration is in `config.py`. You can modify:
- UPLOAD_FOLDER (where documentation is stored)
- MAX_CONTENT_LENGTH (max filesize for uploads)
- ALLOWED_EXTENSIONS (which file types can be uploaded)
- SQLALCHEMY_DATABASE_URI (path to database)
- TYPE_LABELS (part types and their labels)

Set `SECRET_KEY` in the environment to keep sessions between restarts. Set `BACKPLANE_DEBUG=1` for the Flask debugger.

---

## License

Backplane is licensed under the GNU GPLv3.
See LICENSE for full terms.
Essentially, you are free to use, modify, and redistribute, as long as you share alike.

---

## Roadmap/Ideas/etc.

- Barcode/NFC tags
- Check-in/check-out system
- API
- Nicer UI

---

## Contributing

PRs are welcome! Create an issue or fork the repo and submit changes
