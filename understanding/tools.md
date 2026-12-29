llm bas text padh sakta hai aur likh sakta hai, uske alawa web search karna, folders/files kholna, api calls karna, database open karna hai ye sab khud se nahi kar sakta. ye saari cheez karne ke liye "tools" lagte hai.

llm bas dimaag wale kaam karta hai

Kaam: Samajhna                 
example: Messy client doc padh ke samajhna ki process kya hai

Kaam: Sochna / reasoning
example: "Yeh do lines ek doosre se contradict kar rahi hain"

Kaam: Plan karna
example: "Pehle files list karta hoon, phir har file padhta hoon"

Kaam: Decide karna
example: "Ab PDF tool chahiye" ya "Ab mere paas jawab hai"

Kaam: Likhna
example: BRD, code, email, summary

Haath-per wale sare kaam tools karte hai.

Tools basically Python code hote hai jo LLM run karta hai. LLM ko aapka Python code nahi dikhta, sirf tool ka naam aur docstring dikhta hai. Isliye docstring clear hona chahiye.
For example:-

```
@tool("Read PDF")
def read_pdf(path: str) -> str:
    """Read a PDF file and return its full text. Input: the PDF file path."""
    return "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
```

CrewAI mei kya hota hai - 

```
1. CrewAI LLM ko bhejta hai:
   "Sawaal: ITEM-002 stock mein hai?
    Tumhare paas ek tool hai: Get Stock — Returns current stock quantity..."

2. LLM jawab deta hai (khud nahi chalata, sirf bolta hai):
   "Get Stock chalao, input: ITEM-002"

3. CrewAI aapka Python function chalata hai  →  "ITEM-002: 0 units"

4. Result wapas LLM ko jaata hai, aur LLM likhta hai:
   "Nahi, ITEM-002 out of stock hai."
```

Ek analogy

LLM ek smart manager hai jo phone pe baitha hai. Woh godown khud nahi ja sakta. Tools uske assistants hain: "stock check karo", "file padho", "email bhejo". Manager bolta hai kya karna hai, assistant karke result batata hai, aur manager us result ke basis pe aage decide karta hai.

see lesson3.py