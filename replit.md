# Vishnu Career Website

## Overview
A personal career portfolio website built with Python Flask. Displays sections for About, Skills, Experience, Education, and Contact information.

## Project Architecture
- **Framework**: Flask (Python)
- **Frontend**: HTML/CSS templates served by Flask
- **Port**: 5000 (bound to 0.0.0.0)

## File Structure
- `main.py` - Flask application entry point
- `templates/index.html` - Main HTML template
- `static/css/style.css` - Stylesheet
- `pyproject.toml` - Python project configuration

## Running
- Development: `python main.py` (runs on port 5000)
- Production: `gunicorn --bind=0.0.0.0:5000 --reuse-port main:app`

## Recent Changes
- 2026-02-16: Initial setup with Flask, career portfolio template

## User Preferences
- Python-based project (per .gitignore)
