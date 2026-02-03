from app.rag_engine import ApiculturaRAG
import os

def test_memory():
    print("Testing Conversational Memory...")
    try:
        motor = ApiculturaRAG()
        
        # Test 1: Subject definition
        print("\n--- Test 1: What is propolis? ---")
        history = []
        q1 = "O que é própolis?"
        res1 = motor.gerar_resposta(q1, history)
        print(f"Response: {res1['resposta'][:100]}...")
        
        # Update history
        history.append([q1, res1['resposta']])
        
        # Test 2: Reference to the previous subject using "ele" (it)
        print("\n--- Test 2: For what is it used? (referring to propolis) ---")
        q2 = "Para que ele serve?"
        res2 = motor.gerar_resposta(q2, history)
        print(f"Response: {res2['resposta'][:200]}...")
        
        # Check if "própolis" or similar terms are in the response
        if "própolis" in res2['resposta'].lower() or "resina" in res2['resposta'].lower():
            print("\n✅ Success: The model understood the context!")
        else:
            print("\n❌ Failure: The model might have lost the context.")
            
    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    # Ensure GROQ_API_KEY is present (it should be in .env)
    test_memory()
