import axios from "axios";
import { constants } from "../../constants";
import { toast } from "react-toastify";
const api = axios.create({
  baseURL: constants.baseURL, 
});
export const calculateAPI=async(body) =>{
    try{
      const res=await api.post(constants.endpoints.calculate,body)
      return res.data;
    }
    catch(err){
        console.log(err,"Error in calculateAPI",err.response)
        if (err.response) {
        toast.error(`Error: ${err.response.data.detail}`);
      } else {
        toast.error("Server not reachable");
      }
    }
}