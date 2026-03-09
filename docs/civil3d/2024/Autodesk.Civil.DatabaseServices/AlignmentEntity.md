The AlignmentEntity class.
This is an abstract class from which AlignmentCurve inherits.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesAlignmentEntity\
        [Autodesk.Civil.DatabaseServicesAlignmentCurve](AlignmentCurve.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class AlignmentEntity : DisposableWrapper
```

#### VB

```
Public MustInherit Class AlignmentEntity
	Inherits DisposableWrapper
```

#### C++

```
public ref class AlignmentEntity abstract : public DisposableWrapper
```

The AlignmentEntity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b7a3d721-b58d-7fdf-aed1-a594a9e79fc4.htm) | Gets the AlignmentEntity constraint type, either Fixed, Float or Free. |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a4be16b3-2dde-5475-96c7-5bdadfc35aa3.htm) | Gets the ID of the AlignmentEntity after this one. |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8337b03e-ba45-f5c7-1e10-97227ecbe985.htm) | Gets the ID of the AlignmentEntity before this one. |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7d3c1d56-26b8-4b5c-0ad2-ab2fed1bcb58.htm) | Gets the AlignmentEntity id, which is the unique representation of this alignment entity. |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bce8b4a2-52ac-865f-4518-d15a8fcd0ece.htm) | Gets the AlignmentEntity type. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/808f09f5-fb23-5fda-ffaa-b47e623dd269.htm) |  |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/46246d2e-4e26-26e9-7774-fd2d8ca2d4e0.htm) | Gets the number of subentities that make up the AlignmentEntity. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f41e78a4-8238-9a48-9514-72b1c9c2681f.htm) | Gets the collection of applicable design checks. |
|  | [Equals](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dc182b21-47fd-4733-584e-155c662c2220.htm) | (Overrides DisposableWrapper.Equals(Object)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/820d06ca-68ab-2b13-c0fe-a7875a7b2b02.htm) | Validate a specific design check on this entity. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
