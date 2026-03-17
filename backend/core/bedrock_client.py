import boto3

class BedrockClient:

    def __init__(self):

        self.client = boto3.client(
            service_name="bedrock-runtime",
            region_name="us-east-1"
        )

    def invoke_model(self, prompt):

        body = {
            "prompt": prompt,
            "max_tokens_to_sample": 300,
            "temperature": 0.2
        }

        response = self.client.invoke_model(
            modelId="anthropic.claude-3-sonnet-20240229-v1:0",
            body=str(body)
        )

        result = response["body"].read().decode()

        return result