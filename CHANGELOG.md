# Changelog

All notable changes to SmartOrderResolver will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [1.0.0] - 2021-03-15

### Added
- Intent classification using TF-IDF + LinearSVC for 8 complaint types
- Entity extraction for order IDs, phone numbers, addresses, and emails
- Conversational follow-up flow for missing entities
- Auto-resolution for tracking, phone update, address update, and cancellation
- Manual escalation for refunds, exchanges, delivery delays, and payment inquiries
- REST API with Flask for complaint submission and management
- SQLAlchemy models with SQLite for complaint and resolution tracking
- Interactive CLI demo for testing the NLP pipeline
- Comprehensive test suite with 80%+ coverage
- GitHub Actions CI pipeline

## [0.2.0] - 2021-02-28

### Added
- Resolution engine with handler pattern
- Order API client with mock implementation
- Smart follow-up questions for missing entities
- Flask REST API endpoints

## [0.1.0] - 2021-02-15

### Added
- Initial project setup
- Text preprocessor with spaCy and NLTK
- Intent classifier (TF-IDF + LinearSVC)
- Entity extractor with Indonesian phone/address patterns
- Training data generation script (400+ labeled samples)
