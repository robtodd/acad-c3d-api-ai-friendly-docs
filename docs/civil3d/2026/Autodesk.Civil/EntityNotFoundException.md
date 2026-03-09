The exception that's thrown when an attempt is made to access a non-existent entity. For example,
calling ProfileEntity.EntityBefore() on the first entity.

## Inheritance Hierarchy

SystemObject\
  SystemException\
    [Autodesk.CivilCivilException](CivilException.md)\
      Autodesk.CivilEntityNotFoundException\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
[SerializableAttribute]
public class EntityNotFoundException : CivilException
```

#### VB

```
<SerializableAttribute>
Public Class EntityNotFoundException
	Inherits CivilException
```

#### C++

```
[SerializableAttribute]
public ref class EntityNotFoundException : public CivilException
```

The EntityNotFoundException type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [EntityNotFoundException](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f71b355-f197-513b-706a-9c18ca2e1c48.htm) | Initializes a new instance of the EntityNotFoundException class |
|  | [EntityNotFoundException(ErrorStatus)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/49f1e69b-fefb-36df-8674-ebf4da86f002.htm) | Initializes a new instance of the EntityNotFoundException class |
|  | [EntityNotFoundException(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73abfb20-714b-3ff1-f105-393134fa2672.htm) | Initializes a new instance of the EntityNotFoundException class |
|  | [EntityNotFoundException(ErrorStatus, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b577d32c-fc25-93a1-f278-e5ada50b6d6a.htm) | Initializes a new instance of the EntityNotFoundException class |
|  | [EntityNotFoundException(String, Exception)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/91131b99-2e85-17fd-3ddc-00aa1ed4c6d7.htm) | Initializes a new instance of the EntityNotFoundException class |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
