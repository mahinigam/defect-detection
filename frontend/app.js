const { useEffect, useState } = React;

const API_BASE = "";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [logs, setLogs] = useState([]);
  const [label, setLabel] = useState("");
  const [imageId, setImageId] = useState("");
  const [status, setStatus] = useState("");

  const loadLogs = async () => {
    const response = await fetch(`${API_BASE}/logs?limit=25`);
    const data = await response.json();
    setLogs(data.reverse());
  };

  useEffect(() => {
    loadLogs();
  }, []);

  const onSubmit = async (event) => {
    event.preventDefault();
    if (!file) {
      setStatus("Select an image first.");
      return;
    }
    setStatus("Running detection...");
    const formData = new FormData();
    formData.append("file", file);
    const response = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      body: formData,
    });
    const data = await response.json();
    setResult(data);
    setImageId(data.id || "");
    setStatus("Detection complete.");
    loadLogs();
  };

  const onAnnotate = async (event) => {
    event.preventDefault();
    if (!imageId || !label) {
      setStatus("Provide image id and label.");
      return;
    }
    setStatus("Saving annotation...");
    const response = await fetch(`${API_BASE}/annotate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image_id: imageId, label, notes: "" }),
    });
    await response.json();
    setStatus("Annotation saved.");
  };

  const onRetrain = async () => {
    setStatus("Triggering retrain...");
    const response = await fetch(`${API_BASE}/retrain`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ triggered_by: "ui" }),
    });
    const data = await response.json();
    setStatus(`Retrain ${data.status}.`);
  };

  return React.createElement(
    "div",
    { className: "app" },
    React.createElement("header", { className: "hero" }, [
      React.createElement("h1", { key: "title" }, "Defect Detection MVP"),
      React.createElement(
        "p",
        { key: "subtitle" },
        "Few-shot visual inspection pipeline with YOLOv8 + Siamese classifier."
      ),
    ]),
    React.createElement("section", { className: "panel" }, [
      React.createElement("h2", { key: "detect" }, "Run Detection"),
      React.createElement(
        "form",
        { key: "form", onSubmit },
        React.createElement("input", {
          type: "file",
          accept: "image/*",
          onChange: (event) => setFile(event.target.files[0]),
        }),
        React.createElement("button", { type: "submit" }, "Predict")
      ),
      result
        ? React.createElement(
            "div",
            { key: "result", className: "result" },
            React.createElement("p", null, `Image ID: ${result.id}`),
            React.createElement("p", null, `Label: ${result.label}`),
            React.createElement("p", null, `Score: ${result.score}`)
          )
        : null,
    ]),
    React.createElement("section", { className: "panel" }, [
      React.createElement("h2", { key: "annotate" }, "Add Annotation"),
      React.createElement(
        "form",
        { key: "annotateForm", onSubmit: onAnnotate },
        React.createElement("input", {
          type: "text",
          placeholder: "Image ID",
          value: imageId,
          onChange: (event) => setImageId(event.target.value),
        }),
        React.createElement("input", {
          type: "text",
          placeholder: "Label",
          value: label,
          onChange: (event) => setLabel(event.target.value),
        }),
        React.createElement("button", { type: "submit" }, "Save")
      ),
    ]),
    React.createElement("section", { className: "panel" }, [
      React.createElement("h2", { key: "retrain" }, "Retrain"),
      React.createElement(
        "button",
        { key: "retrainButton", onClick: onRetrain },
        "Trigger Retrain"
      ),
      React.createElement(
        "p",
        { key: "status", className: "status" },
        status
      ),
    ]),
    React.createElement("section", { className: "panel" }, [
      React.createElement("h2", { key: "logTitle" }, "Recent Detections"),
      React.createElement(
        "div",
        { key: "log" },
        logs.length
          ? logs.map((entry) =>
              React.createElement(
                "div",
                { key: entry.id, className: "log-item" },
                React.createElement(
                  "span",
                  null,
                  `${entry.timestamp} | ${entry.label} | ${entry.score}`
                )
              )
            )
          : React.createElement("p", null, "No detections yet.")
      ),
    ])
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(
  React.createElement(App)
);
