import React from "react";
import UploadForm from "./components/UploadForm";

function App(){
  return (
    <div>
      <header style={{padding:20, textAlign:"center", background:"#f5f5f5"}}>
        <h1>AI Loan Thẩm định - Demo</h1>
      </header>
      <main style={{padding:20}}>
        <UploadForm />
      </main>
    </div>
  )
}

export default App;
