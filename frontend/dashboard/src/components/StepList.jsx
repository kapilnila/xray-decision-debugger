export default function StepList({ steps, onSelect }) {
  return (
    <div style={{ width: "30%", borderRight: "1px solid #ccc" }}>
      <h4>Execution Steps</h4>

      {steps.map((step, idx) => (
        <div
          key={idx}
          style={{
            padding: 10,
            cursor: "pointer",
            borderBottom: "1px solid #eee"
          }}
          onClick={() => onSelect(step)}
        >
          🔹 {step.name}
        </div>
      ))}
    </div>
  );
}
