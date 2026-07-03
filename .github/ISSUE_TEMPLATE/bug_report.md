name: Bug Report
description: Report a bug to help us improve MediRepo
title: "[BUG] "
labels: ["bug"]
assignees: []

body:
  - type: markdown
    attributes:
      value: "## 🐛 Bug Report"
      
  - type: textarea
    attributes:
      label: "Description"
      description: "Clearly describe the bug"
      placeholder: "What happened that shouldn't have?"
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Steps to Reproduce"
      description: "How can we reproduce the issue?"
      placeholder: |
        1. Go to '...'
        2. Click on '...'
        3. See error
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Expected Behavior"
      description: "What should happen instead?"
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Screenshots"
      description: "Add screenshots if applicable"

  - type: input
    attributes:
      label: "Python Version"
      placeholder: "3.9, 3.10, 3.11"
    validations:
      required: true

  - type: input
    attributes:
      label: "OS"
      placeholder: "Windows, macOS, Linux"
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Additional Context"
      description: "Any other details?"
