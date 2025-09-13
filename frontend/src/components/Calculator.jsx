import { useState } from "react";
import { calculateAPI } from "../services/api";
import { toast } from "react-toastify";
import '../css/Calculator.css'

const Calculator = () => {
  const [num1, setNum1] = useState("");
  const [num2, setNum2] = useState("");
  const [operator, setOperator] = useState("+");
  const [result, setResult] = useState(null);

const calculate = async (e) => {
  e.preventDefault();
  try {
    const res = await calculateAPI({ num1, num2, operator });
    if (res?.status === "success") {
      setResult(res.result)
      toast.success(`Result: ${res.result}`);
    }
  } catch (error) {
    // errors are already handled in calculateAPI
  }
};

  return (
    <div className="calculator-container">
      <div className="calculator-box">
        <h2>Python Calculator</h2>
        <form onSubmit={calculate} className="calculator-form">
          <input
            type="number"
            value={num1}
            onChange={(e) => setNum1(e.target.value)}
            placeholder="First number"
            required
          />
          <select
            value={operator}
            onChange={(e) => setOperator(e.target.value)}
          >
            <option value="+">+</option>
            <option value="-">-</option>
            <option value="*">*</option>
            <option value="/">/</option>
          </select>
          <input
            type="number"
            value={num2}
            onChange={(e) => setNum2(e.target.value)}
            placeholder="Second number"
            required
          />
          <button type="submit">Calculate</button>
        </form>
        {result !== null && <h3>Result: {result}</h3>}
      </div>
    </div>
  );
};

export default Calculator;
