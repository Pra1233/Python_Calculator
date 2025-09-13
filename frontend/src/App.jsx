import Calculator from "./components/Calculator";
import { ToastContainer } from "react-toastify";
import "react-toastify/dist/ReactToastify.css";
const App = () =>{
  return(
    <>
    <Calculator/>
     <ToastContainer position="top-right" autoClose={3000} />
    </>
  )
}

export default App;