INTENTS={"billing":["bill","charge","invoice","refund"],"delivery":["delivered","otp","code","failed"],"account":["password","login","account"],"sales":["price","plan","buy"]}
SENSITIVE=["password","card number","otp is","secret"]
def classify_intent(text):
    t=text.lower(); scores={k:sum(w in t for w in ws) for k,ws in INTENTS.items()}
    best=max(scores,key=scores.get); return best if scores[best] else "general"
def plan_tools(intent):
    return {"billing":["get_invoice","explain_charge"],"delivery":["trace_message","check_route"],"account":["verify_identity"],"sales":["get_plans"],"general":["search_help"]}[intent]
def run_agent(text,confidence=0.9):
    intent=classify_intent(text); sensitive=any(s in text.lower() for s in SENSITIVE)
    escalate=sensitive or confidence<0.65
    return {"intent":intent,"tools":[] if escalate else plan_tools(intent),"escalate":escalate,"reason":"sensitive_or_low_confidence" if escalate else "ready"}
def evaluate(cases):
    ok=sum(run_agent(c["text"],c.get("confidence",0.9))["intent"]==c["intent"] for c in cases)
    return round(ok/len(cases),3) if cases else 0.0
if __name__=="__main__":
    print(run_agent("Why was my invoice charged twice?"))
    print(evaluate([{"text":"OTP code failed","intent":"delivery"},{"text":"Show plan price","intent":"sales"}]))
