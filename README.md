# MediAssist-AI

## Overview

MediAssist-AI is a conversational healthcare assistant built using LangChain, LangGraph, and Gemini 2.5 Flash. The assistant gathers symptoms through interactive conversations, asks relevant follow-up questions, and provides basic health guidance while maintaining context throughout the session.

The project demonstrates how memory-enabled AI systems can improve user interactions in healthcare-related applications.

---

## Features

- Symptom collection
- Follow-up questioning
- Context-aware medical conversations
- Basic health guidance
- Session memory retention
- Gemini-powered reasoning

---

## Unique Features

### Stateful Medical Conversations

The application uses LangGraph's InMemorySaver to retain patient context throughout the conversation.

Benefits:

- Remembers previously mentioned symptoms
- Avoids repetitive questions
- Enables progressive diagnosis workflows
- Creates natural healthcare interactions

---

## Tech Stack

- Python
- LangChain
- LangGraph
- Gemini 2.5 Flash
- InMemorySaver

---

## Architecture

User Symptoms
↓
Medical Assistant Agent
↓
Gemini 2.5 Flash
↓
Context Memory (InMemorySaver)
↓
Health Guidance

---

## Use Cases

- Symptom Collection
- Healthcare Chatbots
- Medical Intake Automation
- Conversational Health Assistants

---

## Skills Demonstrated

- Healthcare AI Applications
- Memory-Enabled Agents
- LangGraph Workflows
- Prompt Engineering
- Conversational Design

---

## Future Improvements

- RAG-Based Medical Knowledge
- Emergency Detection System
- Appointment Scheduling
- Multi-Agent Healthcare Platform
- Patient History Management

---

## Disclaimer

This project is intended for educational purposes only and should not replace professional medical advice.

---

## Author

Built to demonstrate conversational healthcare AI using LangGraph and Gemini.
