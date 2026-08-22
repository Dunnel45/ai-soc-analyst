# AnomalAI

AnomalAI is a local AI-assisted SOC triage project designed to analyse suspicious Windows security alerts.

The goal is to ingest security telemetry from a Windows lab environment, identify suspicious activity, and forward relevant alerts to a locally hosted AI model for analyst-style triage.

## Current Version

v0.1

## Current Functionality

- Loads a Windows security alert from JSON
- Sends the alert to a locally hosted Qwen model through Ollama
- Produces a SOC-style assessment
- Provides severity, supporting evidence, benign explanations, and recommended investigation steps

## Planned Architecture

Windows VM  
↓  
Sysmon / Windows Event Logs  
↓  
Detection Layer  
↓  
Suspicious Alerts  
↓  
AnomalAI  
↓  
Local AI Model  
↓  
SOC Triage Report

## Technologies

- Python
- Ollama
- Qwen
- Windows
- Sysmon
- JSON

## Planned Features

- Structured JSON analysis
- Deterministic detection rules
- MITRE ATT&CK mapping
- Sysmon ingestion
- Splunk integration
- Threat intelligence enrichment
- Incident timeline generation