The CivilApplication class. This is the base class used to access CivilDocument.

**Namespace:** [Autodesk.Civil.ApplicationServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class CivilApplication
```

#### Visual Basic

```
Public NotInheritable Class CivilApplication
```

#### Visual C++

```
public ref class CivilApplication sealed
```

## Remarks

Use the CivilApplication object to get the current document, or to determine what application version is running.

## Examples

CopyC#

```
1// get first profile of first alignment in document
2ObjectId alignID = doc.GetAlignmentIds()[0];
3Alignment oAlignment = ts.GetObject(alignID, OpenMode.ForRead) as Alignment;
```

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.ApplicationServices.CivilApplication\

## See Also

[CivilApplication Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/7397ca6e-65a0-1cb9-d57e-626f7eaf0e5a.htm)

[Autodesk.Civil.ApplicationServices Namespace](_index.md)
