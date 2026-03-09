The exception that is thrown when there is an attempt to use point coordinates that do not exist.
For example, calling Alignment.PointLocation() for a negative station number.

## Inheritance Hierarchy

SystemObject\
  SystemException\
    [Autodesk.CivilCivilException](CivilException.md)\
      Autodesk.CivilPointNotOnEntityException\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
[SerializableAttribute]
public class PointNotOnEntityException : CivilException
```

#### VB

```
<SerializableAttribute>
Public Class PointNotOnEntityException
	Inherits CivilException
```

#### C++

```
[SerializableAttribute]
public ref class PointNotOnEntityException : public CivilException
```

The PointNotOnEntityException type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [PointNotOnEntityException](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1021c6da-da26-0f01-0943-3537cfe8c47b.htm) | Initializes a new instance of the PointNotOnEntityException class |
|  | [PointNotOnEntityException(ErrorStatus)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/388afb87-a48b-a6c3-5046-1a6b004efa37.htm) | Initializes a new instance of the PointNotOnEntityException class |
|  | [PointNotOnEntityException(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18cbd6b3-59ef-d4c7-71db-08e00b39418e.htm) | Initializes a new instance of the PointNotOnEntityException class |
|  | [PointNotOnEntityException(ErrorStatus, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/361a8689-8402-9d81-af4e-c5cb653f04e8.htm) | Initializes a new instance of the PointNotOnEntityException class |
|  | [PointNotOnEntityException(String, Exception)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7eb46e09-0342-b162-6854-efebd0a694e4.htm) | Initializes a new instance of the PointNotOnEntityException class |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
