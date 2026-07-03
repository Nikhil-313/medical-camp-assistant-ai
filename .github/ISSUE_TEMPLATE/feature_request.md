name: Feature Request
description: Suggest an improvement or new feature
title: "[FEATURE] "
labels: ["enhancement"]
assignees: []

body:
  - type: markdown
    attributes:
      value: "## ✨ Feature Request"
      
  - type: textarea
    attributes:
      label: "Description"
      description: "Describe the feature you'd like"
      placeholder: "What would you like to see added?"
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Use Case"
      description: "How would this feature be used?"
      placeholder: "Describe the problem it solves..."
    validations:
      required: true

  - type: textarea
    attributes:
      label: "Possible Solution"
      description: "Suggestions for implementation (optional)"

  - type: checkboxes
    attributes:
      label: "Is this related to"
      options:
        - label: "Appointment Management"
        - label: "AI Features"
        - label: "Telugu Culture"
        - label: "Analytics"
        - label: "UI/UX"
        - label: "Performance"
        - label: "Documentation"

  - type: textarea
    attributes:
      label: "Additional Context"
      description: "Any other details?"
