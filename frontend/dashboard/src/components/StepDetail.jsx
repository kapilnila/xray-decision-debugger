export default function StepDetail({ step }) {
  if (!step) {
    return (
      <div style={{ padding: 20, width: "70%" }}>
        <i>Select a step to inspect decision details</i>
      </div>
    );
  }

  return (
    <div style={{ padding: 20, width: "70%" }}>
      <h3>{step.name}</h3>

      <h4>🧠 Reasoning</h4>
      <pre>{step.reasoning || "—"}</pre>

      <h4>📥 Input</h4>
      <pre>{JSON.stringify(step.input, null, 2)}</pre>

      <h4>📤 Output</h4>
      <pre>{JSON.stringify(step.output, null, 2)}</pre>

      {step.metadata && Object.keys(step.metadata).length > 0 && (
        <>
          <h4>📊 Metadata</h4>
          <pre>{JSON.stringify(step.metadata, null, 2)}</pre>
        </>
      )}
    </div>
  );
}
