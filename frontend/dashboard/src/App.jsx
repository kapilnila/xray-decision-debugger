import { useState } from "react";
import { runExecution } from "./api";
import StepList from "./components/StepList";
import StepDetail from "./components/StepDetail";

function App() {
  const [execution, setExecution] = useState(null);
  const [selectedStep, setSelectedStep] = useState(null);

  const handleRun = async () => {
    const data = await runExecution();
    setExecution(data);
    setSelectedStep(null);
  };

  return (
    <div style={{ padding: 20, fontFamily: "Arial" }}>
      <h2>🔍 X-Ray Decision Debugger</h2>

      <button onClick={handleRun}>▶ Run Demo Pipeline</button>

      {execution && (
        <div style={{ display: "flex", marginTop: 20 }}>
          <StepList
            steps={execution.steps}
            onSelect={setSelectedStep}
          />
          <StepDetail step={selectedStep} />
        </div>
      )}
    </div>
  );
}

export default App;
