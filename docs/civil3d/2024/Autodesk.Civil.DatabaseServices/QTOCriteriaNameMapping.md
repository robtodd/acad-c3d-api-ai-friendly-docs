This class defines a utility class for mapping surface and shape when import criteria to QTOMaterialListCollection.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesQTOCriteriaNameMapping\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class QTOCriteriaNameMapping : IDisposable
```

#### VB

```
Public Class QTOCriteriaNameMapping
	Implements IDisposable
```

#### C++

```
public ref class QTOCriteriaNameMapping : IDisposable
```

The QTOCriteriaNameMapping type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [QTOCriteriaNameMapping](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/712ed3c1-40ff-1445-058c-c3cb486f54eb.htm) | Construct an instance of QTOCriteriaNameMapping class by ObjectId of QuantityTakeOffCriteria and SampleLineGroup. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [isMappingCompleted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d732ab44-2acb-4f2b-3871-dd9d7950d018.htm) | Gets a boolean value which specified whether all surface or shape in criteria have been mapped to an actual object in drawing. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e9ccafaf-8e90-e7c3-1d0b-40595e03ea36.htm) | Releases all resources used by the QTOCriteriaNameMapping |
|  | [GetMappedCorridorShape](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a2380403-6130-4733-c103-a7204d757506.htm) | Get corridor shape which was mapped to the shape name of a material in the criteria. |
|  | [GetMappedSurfaceId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cca4fa60-4795-87c2-a083-31c66df21fd0.htm) | Get an ObjectId of Surface which is mapped to the surface name of a material in the criteria. |
|  | [MapCorridorShape(String, ObjectId, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/af69eb8c-83e0-5f77-d6ce-1f3468f5a207.htm) | Specifies an actual corridor shape to map to all shape with specified name in the criteria. |
|  | [MapCorridorShape(String, String, ObjectId, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ecfdf775-0698-3136-d728-ed8526b16f41.htm) | Specifies an actual corridor shape to map to the shape name of a material in the criteria. |
|  | [MapSurface(String, ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c8173960-70f2-20bf-8e61-a3cbfa986736.htm) | Specifies an actual surface to map to all surface with specified name in the criteria. |
|  | [MapSurface(String, String, ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3b49a0ad-5dfa-b6b1-64fb-1f1eb01a4bfd.htm) | Specifies an actual surface to map to the surface name of a material in the criteria. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
