The CivilDocument class. This is the root object for accessing settings, styles, and C3D entities, Alignment etc.

**Namespace:** [Autodesk.Civil.ApplicationServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class CivilDocument : DisposableWrapper
```

#### Visual Basic

```
Public NotInheritable Class CivilDocument _
	Inherits DisposableWrapper
```

#### Visual C++

```
public ref class CivilDocument sealed : public DisposableWrapper
```

## Examples

CopyC#

```
1// get first profile of first alignment in document
2ObjectId alignID = doc.GetAlignmentIds()[0];
3Alignment oAlignment = ts.GetObject(alignID, OpenMode.ForRead) as Alignment;
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.ApplicationServices.CivilDocument\

## See Also

[CivilDocument Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/6b21bf2d-709c-3fc8-5133-abded01ec6ed.htm)

[Autodesk.Civil.ApplicationServices Namespace](_index.md)
