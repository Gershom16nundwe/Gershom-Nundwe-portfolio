# FreshFold Laundry — Bilingual Interface Specification

## Overview
English/Simplified Chinese front-end prototype demonstrating a laundry-service user journey: selecting a service, previewing a booking, reviewing sample orders and viewing sample tracking status.

## Objectives
- Consistent English and Chinese interface.
- Present an illustrative service catalogue.
- Demonstrate booking-form layout and local preview.
- Demonstrate sample orders and order tracking.
- Support desktop and mobile viewports.

## Functional requirements
- FR-01: Switch interface language between English and Chinese.
- FR-02: View sample laundry services and illustrative prices.
- FR-03: Enter name, phone, service and preferred date.
- FR-04: Preview a booking message locally.
- FR-05: Open a sample My Orders view.
- FR-06: Open a sample Track Order view with progress indicator.

## Non-functional requirements
Responsive layout; readable bilingual labels; no external dependencies; demo-only actions and sample data must be clearly labelled.

## Proposed implementation
HTML5, CSS3 and vanilla JavaScript for language switching, tabs and booking preview. No server/database/API needed for the demo.

## Acceptance criteria and test plan
Switch both languages; enter booking details; test preview; open Orders and Tracking; test mobile layout; confirm no external assets are required.

## Scope and limitations
No booking submission, authentication, persistent order history, payment, staff notification or delivery integration. Prices and references are illustrative only.
