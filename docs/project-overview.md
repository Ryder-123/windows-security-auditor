# Project Overview

## Project Title
Windows Security & Vulnerability Audit Tool

## Introduction

With the increasing use of computers for personal, academic and professional activities, maintaining proper system security has become essential.

Windows operating systems provide several built-in security mechanisms, including firewalls, antivirus protection, account security policies and network protocols. However, these configurations may not always be properly enabled or maintained.

The Windows Security & Vulnerability Audit Tool is developed to examine selected Windows security configurations and identify potential weaknesses that may affect system security.

## Problem Statement

Users may be unaware of important security misconfigurations in their Windows systems. Manually checking multiple security settings can also be time-consuming and inconvenient.

This project aims to simplify the basic security auditing process by automating selected configuration checks and presenting the results through a centralized scoring mechanism.

## Proposed Solution

The proposed solution is a Python-based auditing application that uses native Windows utilities and PowerShell commands to inspect seven predefined security configurations.

The application identifies potential security issues, assigns severity levels, calculates a final security score and displays recommendations for improving system security.

## Project Objectives

1. Automate selected Windows security configuration checks.
2. Identify potentially insecure system settings.
3. Classify detected issues according to severity.
4. Calculate a numerical security score.
5. Provide understandable remediation recommendations.

## Scope of the Project

The current implementation focuses on seven areas:

- Administrator privileges.
- Windows Update-related information.
- Windows Firewall.
- Microsoft Defender real-time protection.
- Account lockout policy.
- SMBv1 protocol.
- Remote Desktop configuration.

The project is intended for basic Windows security configuration auditing and educational demonstration.

## Expected Outcome

The expected outcome is a command-line application capable of examining selected Windows security settings and presenting a structured summary of potential security issues.

The application helps users understand their system's security configuration and the importance of maintaining appropriate security controls.

## Conclusion

This project demonstrates how Python can be integrated with native Windows utilities to automate basic cybersecurity-related tasks. It also provides practical exposure to system administration, security assessment, command execution and risk-based scoring.
