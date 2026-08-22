# 🎙️ Meeting Summarizer

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.2.0-blue.svg)](https://reactjs.org/)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

**Meeting Summarizer** is an AI-powered web application that transcribes meeting audio files and generates action-oriented summaries. It uses OpenAI's Whisper for transcription and GPT-4 for intelligent summarization, making meeting recaps quick and efficient.

## ✨ Features

- 🎙️ **Audio Transcription** - Convert meeting audio to text using OpenAI Whisper
- 🤖 **AI-Powered Summarization** - Generate structured summaries using GPT-4
- 📋 **Action Items Extraction** - Automatically identify tasks, assignees, and deadlines
- ✅ **Key Decisions** - Highlight main decisions made during meetings
- 💬 **Discussion Points** - Extract key topics discussed
- 🚀 **Next Steps** - Identify follow-up actions
- 📄 **Full Transcript** - Access complete meeting transcript
- 📥 **Export Options** - Download summaries as JSON, Markdown, or HTML
- 🎨 **Modern UI** - Clean, responsive interface with drag-and-drop upload
- 📱 **Mobile Responsive** - Works on all devices

## 🛠️ Tech Stack

### Backend

- **Framework**: FastAPI (Python)
- **ASR API**: OpenAI Whisper
- **LLM**: OpenAI GPT-4
- **File Handling**: Python-multipart
- **Validation**: Pydantic

### Frontend

- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: CSS3 with modern design
- **HTTP Client**: Axios
- **File Upload**: React Dropzone
- **Icons**: React Icons
- **Loading**: React Loader Spinner
- **Notifications**: React Toastify

### DevOps

- **Containerization**: Docker & Docker Compose
- **Version Control**: Git

## 📁 Project Structure
