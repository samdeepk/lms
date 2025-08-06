## Aviation Knowledge Graph Parser Module

### Overview
This parser module is designed to be triggered by either a UI action or a Pub/Sub event. It can parse knowledge from various sources:
- Local files
- Google Cloud Storage (GCS)
- Firebase Storage
- Google Drive

### Trigger Mechanism
- **UI Trigger:** Admin/user initiates parsing from the web/mobile app.
- **Pub/Sub Trigger:** Automated or scheduled event triggers parsing (e.g., new file upload).

### Input Sources
- **Local Files:** Read from server or local disk.
- **GCS:** Use service account credentials to access buckets.
- **Firebase Storage:** Access via Firebase SDK and credentials.
- **Google Drive:** Use Google Drive API with service account credentials.

### Credentials
- Store service account files securely in a `credentials/` directory.
- Load credentials dynamically based on source type.

### Next Steps
- Implement file handlers for each source.
- Add trigger listeners (UI and Pub/Sub).
- Parse and extract knowledge into graph nodes.
