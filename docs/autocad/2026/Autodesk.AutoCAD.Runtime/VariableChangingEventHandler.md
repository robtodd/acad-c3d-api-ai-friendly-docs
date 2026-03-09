### Description

A delegate implemented by observers that are interested in variable changing events.

### C#

```
public delegate void VariableChangingEventHandler(object sender, VariableChangingEventArgs e);
```

### Visual Basic

```
Public Delegate Sub VariableChangingEventHandler(object sender, VariableChangingEventArgs e) As void
```

### Parameters

| Parameters | Description |
| --- | --- |
| sender | Object that fired the event |
| e | VariableChangingEventArgs |

### Example 1

var.Changing += new VariableChangingEventHandler(OnVarChanging); //add new event handler

### Example 2

var.Changing -= new VariableChangingEventHandler(OnVarChanging); //remove event handler
