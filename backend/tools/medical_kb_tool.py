import boto3


class MedicalKnowledgeTool:

    def __init__(self):

        self.client = boto3.client(
            service_name="bedrock-agent-runtime",
            region_name="us-east-1"
        )

        self.knowledge_base_id = "YOUR_KB_ID"

    def search(self, query):

        response = self.client.retrieve(
            knowledgeBaseId=self.knowledge_base_id,
            retrievalQuery={
                "text": query
            }
        )

        results = []

        for item in response["retrievalResults"]:
            results.append(item["content"]["text"])

        return results