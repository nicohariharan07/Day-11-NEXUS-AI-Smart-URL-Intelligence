
# 🚀 NEXUS AI Smart URL Intelligence

### Day 11 Project | Free & Local

**NEXUS AI Smart URL Intelligence** is a website analysis tool built using Python, n8n, and JavaScript. It accepts a website URL, checks its availability, extracts basic website information, measures response time, and generates a structured intelligence report.

---

## 📌 Project Overview

The main objective of this project is to automate basic website analysis using a Python backend and n8n workflow automation.

### What Does It Do?

1. Accepts a website URL.
2. Checks whether the website is reachable.
3. Extracts the page title.
4. Extracts the meta description.
5. Identifies the HTTP status code.
6. Measures website response time.
7. Checks whether HTTPS is enabled.
8. Counts HTML links.
9. Measures HTML page size.
10. Generates a formatted intelligence report.

---

## ✨ Features

- URL validation
- Website availability checking
- Page title extraction
- Meta description extraction
- HTTP status detection
- Response time measurement
- HTTPS indicator detection
- HTML content analysis
- Total link counting
- Automated report generation

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend URL analysis |
| n8n | Workflow automation |
| JavaScript | Report generation |
| HTTP Request | API communication |
| JSON | Data exchange |
| HTML Parser | Website information extraction |

---

## 📂 Project Structure

```text
DAY-11-NEXUS-AI/
│
├── url_analyzer.py
├── README.md
│
└── screenshots/
    ├── workflow.png
    ├── api-health.png
    ├── api-analysis.png
    └── output.png
```

---

## ⚙️ Requirements

- Python 3
- n8n
- Web browser
- Internet connection
- Windows / Linux / macOS

No paid API key is required for the described local workflow.

---

## 📥 Installation

### Step 1: Create Project Folder

```bash
mkdir DAY-11-NEXUS-AI
cd DAY-11-NEXUS-AI
```

### Step 2: Create Python File

Create a file named:

```text
url_analyzer.py
```

Paste the complete Python backend implementation into this file.

### Step 3: Check Python Installation

```bash
python --version
```

---

## 🐍 Run Python Backend

Start the Python server:

```bash
python url_analyzer.py
```

The server uses the following local configuration:

```text
Host: 127.0.0.1
Port: 8767
```

Expected startup message:

```text
=============================================
     NEXUS AI URL INTELLIGENCE
=============================================
Server running at http://127.0.0.1:8767
Health endpoint: /health
Analysis endpoint: /analyze
Press CTRL + C to stop the server
=============================================
```

Keep the terminal running.

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API availability |
| POST | `/analyze` | Analyzes a website URL |

### Health Check

Open:

```text
http://127.0.0.1:8767/health
```

Expected response:

```json
{
  "status": "online",
  "project": "NEXUS AI URL Intelligence",
  "port": 8767
}
```

---

## 🧪 Test API Using PowerShell

Open another PowerShell window.

```powershell
$body = @{
    url = "https://example.com"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8767/analyze" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

The API returns website analysis in JSON format.

---

# 🔄 n8n Workflow Integration

## Step 1: Open n8n

```text
http://localhost:5678
```

Create a new workflow.

**Workflow Name:**

```text
DAY 11 - NEXUS AI Smart URL Intelligence
```

## Step 2: Add Workflow Nodes

Add the following four nodes:

```text
Manual Trigger
      |
      v
  Edit Fields
      |
      v
 HTTP Request
      |
      v
     Code
```

---

## Node 1: Manual Trigger

- Add Manual Trigger.
- No additional configuration required.
- Starts the workflow manually.

## Node 2: Edit Fields

Create the following field:

| Setting | Value |
|---|---|
| Field Name | url |
| Type | String |
| Value | https://example.com |

This node accepts the website URL.

## Node 3: HTTP Request

Configure the HTTP Request node:

| Setting | Value |
|---|---|
| Method | POST |
| URL | http://127.0.0.1:8767/analyze |
| Send Body | ON |
| Body Content Type | JSON |
| Specify Body | Using Fields Below |

### Body Parameters

| Name | Value |
|---|---|
| url | `{{$json.url}}` |

Set the value in Expression mode.

This node sends the URL to the Python backend.

## Node 4: Code

Configure:

- Language: JavaScript
- Mode: Run Once for All Items

### JavaScript Code

```javascript
const data = $input.first().json;

if (data.status !== "success") {
  return [{
    json: {
      status: "error",
      message: data.message || data.error || "Analysis failed"
    }
  }];
}

const website = data.website_information || {};
const connection = data.connection_analysis || {};
const content = data.content_analysis || {};
const metadata = data.metadata || {};

function clean(value) {
  if (value === undefined || value === null || value === "") {
    return "Not Available";
  }

  return String(value).replace(/\s+/g, " ").trim();
}

const report = [
  "==================================================",
  "          NEXUS AI URL INTELLIGENCE",
  "==================================================",
  "",
  "[ 1. WEBSITE INFORMATION ]",
  "",
  `Website URL       : ${clean(website.original_url)}`,
  `Final URL         : ${clean(website.final_url)}`,
  `Domain            : ${clean(website.domain)}`,
  `Page Title        : ${clean(website.page_title)}`,
  `Description       : ${clean(website.description)}`,
  "",
  "--------------------------------------------------",
  "",
  "[ 2. CONNECTION ANALYSIS ]",
  "",
  `Website Status    : ${connection.reachable ? "ONLINE" : "OFFLINE"}`,
  `HTTP Status Code  : ${clean(connection.http_status_code)}`,
  `HTTPS Enabled     : ${connection.https_enabled ? "YES" : "NO"}`,
  `Response Time     : ${clean(connection.response_time_ms)} ms`,
  "",
  "--------------------------------------------------",
  "",
  "[ 3. CONTENT ANALYSIS ]",
  "",
  `HTML Page         : ${content.html_page ? "YES" : "NO"}`,
  `Total Links       : ${clean(content.total_links)}`,
  `HTML Size         : ${clean(content.html_size_bytes)} bytes`,
  "",
  "--------------------------------------------------",
  "",
  "[ 4. PERFORMANCE ]",
  "",
  `Processing Time   : ${clean(data.processing_time_ms)} ms`,
  `Engine Version    : ${clean(metadata.version)}`,
  "",
  "==================================================",
  "              ANALYSIS COMPLETED",
  "=================================================="
].join("\n");

return [{
  json: {
    status: "success",
    project: "NEXUS AI URL Intelligence",
    report: report,
    analysis: data
  }
}];
```

**Important:** The JavaScript expects the field names shown in the example API structure. Ensure they match your Python backend response.

---

## 📊 Expected Intelligence Report

```text
==================================================
          NEXUS AI URL INTELLIGENCE
==================================================

[ 1. WEBSITE INFORMATION ]

Website URL       : https://example.com
Final URL         : https://example.com
Domain            : example.com
Page Title        : Example Domain
Description       : Example description

--------------------------------------------------

[ 2. CONNECTION ANALYSIS ]

Website Status    : ONLINE
HTTP Status Code  : 200
HTTPS Enabled     : YES
Response Time     : 250 ms

--------------------------------------------------

[ 3. CONTENT ANALYSIS ]

HTML Page         : YES
Total Links       : 1
HTML Size         : 1256 bytes

--------------------------------------------------

[ 4. PERFORMANCE ]

Processing Time   : 250 ms
Engine Version    : 1.0

==================================================
              ANALYSIS COMPLETED
==================================================
```

*This is illustrative output. Actual results depend on the website.*

---

## 🧪 Test Different Websites

| Website | Purpose |
|---|---|
| https://example.com | Basic testing |
| https://www.python.org | Metadata extraction |
| https://www.wikipedia.org | Content analysis |
| https://github.com | Website response testing |

Some websites may block automated requests or return incomplete information.

---

## 🖥️ Viewing Output in n8n

1. Execute the workflow.
2. Open the Code node.
3. Go to the Output section.
4. Select JSON view instead of Table.
5. Expand the `report` field.

This displays the complete multiline report.

---

## ⚠️ Troubleshooting

| Problem | Solution |
|---|---|
| Connection refused | Start the Python server |
| Invalid URL | Include HTTP or HTTPS |
| Website unreachable | Check internet connection |
| Request timeout | Try another website |
| API connection error | Verify host and port |
| Missing JSON fields | Check Python API response |
| Report formatting issue | Use JSON output view |

**Docker Note:** If n8n runs inside Docker and Python runs on the host machine, `127.0.0.1` may not work. Depending on your setup, try `host.docker.internal`.

---

## 🔐 Security and Limitations

This is a basic website information checker, not a complete security scanner.

- HTTPS does not guarantee website safety.
- HTTP status codes do not identify malware.
- Website metadata may be incomplete or misleading.
- Some websites block automated requests.
- URL analysis should validate public IP addresses and re-check redirect destinations.
- Private and local network addresses should be blocked to reduce SSRF risks.
- Do not expose the local API publicly without appropriate security controls.

---

## 🚀 Future Enhancements

- PDF report generation
- Website monitoring
- DNS analysis
- SSL certificate expiry checking
- HTTP security-header analysis
- Redirect-chain analysis
- Web-based dashboard
- Previous report history
- Advanced website security analysis

These are planned improvements, not features currently implemented.

---

## 🎓 Learning Outcomes

Through this project, I learned:

1. Python HTTP server development.
2. URL validation and HTTP requests.
3. HTML parsing and metadata extraction.
4. JSON API development.
5. Python and n8n integration.
6. HTTP Request node configuration.
7. JavaScript data processing.
8. Automated report generation.
9. API troubleshooting.
10. Basic website security considerations.

---

## 📸 Screenshots

Add your actual screenshots to the `screenshots` folder.

### n8n Workflow

![Workflow](screenshots/workflow.png)

### API Health Check

![API Health](screenshots/api-health.png)

### Python API Analysis

![API Analysis](screenshots/api-analysis.png)

### Final Intelligence Report

![Final Report](screenshots/output.png)

---

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | NEXUS AI Smart URL Intelligence |
| Day | Day 11 |
| Category | AI Automation |
| Backend | Python |
| Automation | n8n |
| Programming | JavaScript |
| Cost | Free & Local |

---

## 📚 References

- [Python Documentation](https://docs.python.org/3/)
- [n8n Documentation](https://docs.n8n.io/)
- [n8n HTTP Request Node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
- [n8n Code Node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/)

---

**NEXUS AI Smart URL Intelligence**

*Analyze. Understand. Automate.* 🚀
