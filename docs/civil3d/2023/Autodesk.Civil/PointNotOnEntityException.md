The exception that is thrown when there is an attempt to use point coordinates that do not exist.
For example, calling Alignment.PointLocation() for a negative station number.

**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
[SerializableAttribute]
public class PointNotOnEntityException : CivilException
```

#### Visual Basic

```
<SerializableAttribute> _
Public Class PointNotOnEntityException _
	Inherits CivilException
```

#### Visual C++

```
[SerializableAttribute]
public ref class PointNotOnEntityException : public CivilException
```

## Inheritance Hierarchy

System.Object\
  System.Exception\
    [Autodesk.Civil.CivilException](CivilException.md)\
      Autodesk.Civil.PointNotOnEntityException\

## See Also

[PointNotOnEntityException Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/57851a68-7249-5280-4782-58f778b6384f.htm)

[Autodesk.Civil Namespace](_index.md)
