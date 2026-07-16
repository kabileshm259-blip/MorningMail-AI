
"""
MorningMail AI - AWS Lambda Function
=====================================
An Always-On AI Agent that sends a daily motivational morning email
to a university student preparing for software engineering placements.

Triggered daily at 7:00 AM via Amazon EventBridge Scheduler.

AWS Services Used:
- AWS Lambda (compute)
- Amazon EventBridge Scheduler (trigger)
- Amazon Bedrock (AI text generation via Converse API)
- Amazon SES (email delivery)
"""

import os
import logging
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

# Configure logging for CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Environment variables
SENDER_EMAIL = os.environ["SENDER_EMAIL"]
RECIPIENT_EMAIL = os.environ["RECIPIENT_EMAIL"]
MODEL_ID = os.environ["MODEL_ID"]

# AWS Region (uses Lambda runtime variable with fallback for local testing)
AWS_REGION = os.getenv("AWS_REGION", "eu-north-1")

# Initialize AWS clients
bedrock_client = boto3.client("bedrock-runtime", region_name=AWS_REGION)
ses_client = boto3.client("ses", region_name=AWS_REGION)


def generate_prompt(today_date: str) -> str:
    """Build the prompt for Amazon Bedrock requesting the morning email content."""
    prompt = (
        f"Today's date is {today_date}.\n\n"
        "You are MorningMail AI, a personal mentor for Kabilesh, a third-year "
        "Electronics and Communication Engineering student who is preparing for "
        "software engineering placements while actively learning AWS.\n\n"
        "Generate a morning productivity email in plain text format with the following sections:\n\n"
        "1. Today's Date - Display the date clearly at the top.\n"
        "2. Motivational Quote - Provide one inspiring motivational quote relevant to "
        "career growth, perseverance, or learning in tech.\n"
        "3. Three Productivity Tips - Provide exactly three practical, actionable productivity tips "
        "specific to placement preparation, DSA practice, AWS learning, projects, or "
        "interview preparation.\n"
        "4. One Focus Task - Suggest one specific focus task for today related to "
        "software engineering placement preparation (e.g., solve a specific type of LeetCode problem, "
        "build a small AWS project, review a system design concept, practice a behavioral question).\n"
        "5. Closing Message - End with one short encouraging closing message to boost "
        "confidence and motivation.\n\n"
        "Requirements:\n"
        "- Maximum 200 words.\n"
        "- Plain text only.\n"
        "- No markdown.\n"
        "- No HTML.\n"
        "- No emojis.\n"
        "- Avoid generic motivational advice.\n"
        "- Make suggestions specific to placement preparation, DSA practice, AWS learning, "
        "projects, and interview preparation.\n"
        "- Keep the tone supportive, realistic, and actionable.\n"
        "- Address Kabilesh by name.\n"
        "- Avoid repeating quotes, productivity tips, or focus tasks from previous days whenever possible."
    )
    return prompt


def call_bedrock(prompt: str) -> str:
    """Call Amazon Bedrock using the Converse API and extract the generated text."""
    logger.info("Bedrock request sent")

    # Build the message payload for the Converse API
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "text": prompt
                }
            ]
        }
    ]

    # Call the Converse API
    response = bedrock_client.converse(
        modelId=MODEL_ID,
        messages=messages,
        inferenceConfig={
            "maxTokens": 1024,
            "temperature": 0.7,
            "topP": 0.9
        }
    )

    logger.info("Bedrock response received")

    # Safe extraction with full validation at each level
    output = response.get("output")
    if not output:
        raise ValueError("Bedrock returned an unexpected response format.")

    message = output.get("message")
    if not message:
        raise ValueError("Bedrock returned an unexpected response format.")

    content = message.get("content")
    if not content or len(content) == 0:
        raise ValueError("Bedrock returned an unexpected response format.")

    if "text" not in content[0]:
        raise ValueError("Bedrock returned an unexpected response format.")

    generated_text = content[0]["text"]

    return generated_text


def send_email(subject: str, body: str) -> dict:
    """Send an email using Amazon SES."""
    response = ses_client.send_email(
        Source=SENDER_EMAIL,
        Destination={
            "ToAddresses": [RECIPIENT_EMAIL]
        },
        Message={
            "Subject": {
                "Data": subject,
                "Charset": "UTF-8"
            },
            "Body": {
                "Text": {
                    "Data": body,
                    "Charset": "UTF-8"
                }
            }
        }
    )

    logger.info("SES email sent successfully")
    return response


def lambda_handler(event, context):
    """
    AWS Lambda handler function.
    Triggered by Amazon EventBridge Scheduler daily at 7:00 AM.
    Generates a motivational morning email using Amazon Bedrock
    and sends it via Amazon SES.
    """
    logger.info("Lambda started")

    try:
        # Step 1: Generate today's date
        today_date = datetime.now(timezone.utc).strftime("%A, %B %d, %Y")
        today_short = datetime.now(timezone.utc).strftime("%B %d")
        logger.info(f"Generated date: {today_date}")

        # Step 2: Build the prompt
        prompt = generate_prompt(today_date)
        logger.info("Prompt built successfully")

        # Step 3 & 4 & 5 & 6: Call Bedrock and extract generated text
        generated_text = call_bedrock(prompt)
        logger.info(f"Generated text length: {len(generated_text)} characters")

        # Step 7: Send the email via SES with dynamic subject
        email_subject = f"MorningMail AI | {today_short} ☀️"
        send_email(subject=email_subject, body=generated_text)

        # Step 8: Return HTTP 200 on success
        logger.info("Lambda completed successfully")
        return {
            "statusCode": 200,
            "body": "Morning email sent successfully."
        }

    except ClientError as e:
        # Handle AWS service-specific errors
        error_code = e.response["Error"]["Code"]
        error_message = e.response["Error"]["Message"]
        logger.error(f"AWS ClientError: {error_code} - {error_message}")
        return {
            "statusCode": 500,
            "body": "Failed to generate or send morning email."
        }

    except KeyError as e:
        # Handle missing keys in response parsing
        logger.error(f"KeyError while parsing response: {str(e)}")
        return {
            "statusCode": 500,
            "body": "Failed to generate or send morning email."
        }

    except ValueError as e:
        # Handle unexpected Bedrock response format
        logger.error(f"ValueError: {str(e)}")
        return {
            "statusCode": 500,
            "body": "Failed to generate or send morning email."
        }

    except Exception as e:
        # Handle all other unexpected exceptions
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return {
            "statusCode": 500,
            "body": "Failed to generate or send morning email."
        }

