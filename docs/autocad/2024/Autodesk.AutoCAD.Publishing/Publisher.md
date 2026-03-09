### Description

This .NET class implements events defined by the `AcDMMReactor`, `AcPublishReactor`, and `AcPublishUiReactor` ObjectARX classes.

Clients must derive from and instantiate `AcDMMReactor`. These reactors are called only during Publish to DWF operations. Clients are responsible for obtaining configuration data for their metadata publication from the `AcPublishReactor`.

Clients who want notifications of key publish events can derive from `AcPublishReactor` and implement their own reactors.

`AcPublishUiReactor` provides notification for `AcPublish` options UI events.

### Class Hierarchy

```
Autodesk.AutoCAD.Publishing.Publisher
```

### Visual Basic

```
Public sealed Class Publisher
Inherits MarshalByRefObject
```

### C#

```
public sealed class Publisher : MarshalByRefObject;
```

### Links

[Publisher Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Publishing_Publisher.html), [Publisher Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Publishing_Publisher.html), [Publisher Events](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_Publishing_Publisher.html)
