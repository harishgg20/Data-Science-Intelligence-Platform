print("Testing Imports...")
try:
    import src.auth
    print("✅ src.auth OK")
    import src.pages.home
    print("✅ src.pages.home OK")
    import app
    print("✅ app imported OK")
    
    print("Testing Agents...")
    import src.agents.base_agent
    print("✅ BaseAgent OK")
    import src.agents.data_agent
    print("✅ DataAgent OK")
    import src.agents.eda_agent
    print("✅ EdaAgent OK")
    import src.agents.cleaning_agent
    print("✅ CleaningAgent OK")
    import src.agents.feature_agent
    print("✅ FeatureAgent OK")
    import src.agents.ml_agent
    print("✅ MlAgent OK")
    import src.agents.explanation_agent
    print("✅ ExplanationAgent OK")
    import src.agents.memory_agent
    print("✅ MemoryAgent OK")
    
except Exception as e:
    print(f"❌ IMPORT ERROR: {e}")
    import traceback
    traceback.print_exc()
