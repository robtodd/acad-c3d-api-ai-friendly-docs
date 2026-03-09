### Description

Notification flags used in a task dialog callback.

### Visual Basic

```
Public Enum TaskDialogNotification
  Created
  Navigated
  ButtonClicked
  HyperlinkClicked
  Timer
  Destroyed
  RadioButtonClicked
  DialogConstructed
  VerificationClicked
  Help
  ExpandoButtonClicked
  ExtraCheckBoxClicked
End Enum
```

### C#

```
public enum TaskDialogNotification {
  Created,
  Navigated,
  ButtonClicked,
  HyperlinkClicked,
  Timer,
  Destroyed,
  RadioButtonClicked,
  DialogConstructed,
  VerificationClicked,
  Help,
  ExpandoButtonClicked,
  ExtraCheckBoxClicked
}
```

### Members

| Members | Description |
| --- | --- |
| Created | Task dialog is created. |
| Navigated | Hyperlink was navigated to. |
| ButtonClicked | Button is clicked. |
| HyperlinkClicked | Hyperlink is clicked. |
| Timer | Timer message. |
| Destroyed | Task dialog is destroyed. |
| RadioButtonClicked | Radio button is clicked. |
| DialogConstructed | Dialog is constructed. |
| VerificationClicked | Verification check box is clicked. |
| Help | Help is invoked. |
| ExpandoButtonClicked | Expander button is clicked. |
