from app.retriever import Retriever
from app.generator import Generator


class RAGApplication:

    def __init__(self):

        print("Loading retriever...")
        self.retriever = Retriever()

        print("Loading generator...")
        self.generator = Generator()

        print("\nRAG application ready!")

    def ask(self, question: str):

        # Step 1: Retrieve relevant chunks
        chunks = self.retriever.search(
            question,
            limit=5
        )

        # Step 2: Generate answer
        result = self.generator.generate_answer(
            question,
            chunks
        )

        return result


def print_result(question, result):

    print("\n" + "=" * 70)
    print("QUESTION")
    print("=" * 70)

    print(question)

    print("\n" + "=" * 70)
    print("ANSWER")
    print("=" * 70)

    print(result["answer"])

    if result["sources"]:

        print("\n" + "=" * 70)
        print("SOURCES")
        print("=" * 70)

        for i, source in enumerate(
            result["sources"],
            start=1
        ):

            print(f"\nSource {i}")

            print(
                f"Document: "
                f"{source['document_name']}"
            )

            print(
                f"Page: "
                f"{source['page_number']}"
            )

            if "score" in source:
                print(
                    f"Relevance Score: "
                    f"{source['score']:.4f}"
                )

            print("\nRetrieved Text:")

            print(
                f"\"{source['text']}\""
            )

    print("\n")


if __name__ == "__main__":

    app = RAGApplication()

    while True:

        question = input(
            "\nEnter your question "
            "(or type 'exit'): "
        )

        if question.lower().strip() == "exit":
            print("Goodbye!")
            break

        if not question.strip():
            continue

        try:

            result = app.ask(question)

            print_result(
                question,
                result
            )

        except KeyboardInterrupt:

            print("\n\nExiting...")
            break

        except Exception as e:

            print(
                f"\nUnexpected error: {e}"
            )