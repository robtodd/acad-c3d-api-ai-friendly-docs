The exception that's thrown when an attempt is made to access a non-existent entity. For example,
calling ProfileEntity.EntityBefore() on the first entity.

**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
[SerializableAttribute]
public class EntityNotFoundException : CivilException
```

#### Visual Basic

```
<SerializableAttribute> _
Public Class EntityNotFoundException _
	Inherits CivilException
```

#### Visual C++

```
[SerializableAttribute]
public ref class EntityNotFoundException : public CivilException
```

## Inheritance Hierarchy

System.Object\
  System.Exception\
    [Autodesk.Civil.CivilException](CivilException.md)\
      Autodesk.Civil.EntityNotFoundException\

## See Also

[EntityNotFoundException Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/63156ac6-7470-4cf1-67b7-becfd1fd47d5.htm)

[Autodesk.Civil Namespace](_index.md)
