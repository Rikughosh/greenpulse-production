import { LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";
const data=[{day:"Mon",emissions:160},{day:"Tue",emissions:150},{day:"Wed",emissions:140},{day:"Thu",emissions:130},{day:"Fri",emissions:120}];
export default function Dashboard(){
 return(<div style={{padding:30}}>
 <h1>🌱 GreenPulse AI</h1>
 <LineChart width={600} height={300} data={data}>
 <XAxis dataKey="day"/><YAxis/><Tooltip/>
 <Line dataKey="emissions" stroke="#16a34a"/>
 </LineChart></div>);
}
