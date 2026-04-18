from app.agent import agent_loop

def main():
    print("🚀 AI DevOps Agent Started (type 'exit' to quit)\n")

    while True:
        try:
            query = input("Ask your DevOps AI: ")

            # Exit condition
            if query.lower() in ["exit", "quit"]:
                print("👋 Exiting...")
                break

            result = agent_loop(query)

            print("\n=== FINAL ANSWER ===\n")
            print(result)
            print("\n" + "="*50 + "\n")

        except KeyboardInterrupt:
            print("\n👋 Interrupted. Exiting...")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
