This class encapsulates a standard point group query.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class StandardPointGroupQuery : PointGroupQuery
```

#### Visual Basic

```
Public Class StandardPointGroupQuery _
	Inherits PointGroupQuery
```

#### Visual C++

```
public ref class StandardPointGroupQuery : public PointGroupQuery
```

## Remarks

This type of query is constructed by setting the various Include\* and
Exclude\* properties, and the QueryString is calculated. See the
[!:CustomPointGroupQuery] for a query object that lets you construct
complex selectors by setting the QueryString directly.

## Inheritance Hierarchy

System.Object\
  [Autodesk.Civil.DatabaseServices.PointGroupQuery](PointGroupQuery.md)\
    Autodesk.Civil.DatabaseServices.StandardPointGroupQuery\

## See Also

[StandardPointGroupQuery Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/0c174ae1-2fe0-916e-06f8-036f21c580c5.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
