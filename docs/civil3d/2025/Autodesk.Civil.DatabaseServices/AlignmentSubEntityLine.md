The AlignmentSubEntityLine class.
This class represents the line object in AlignmentEntity objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentSubEntity](AlignmentSubEntity.md)\
        Autodesk.Civil.DatabaseServicesAlignmentSubEntityLine\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class AlignmentSubEntityLine : AlignmentSubEntity
```

#### VB

```
Public Class AlignmentSubEntityLine
	Inherits AlignmentSubEntity
```

#### C++

```
public ref class AlignmentSubEntityLine : public AlignmentSubEntity
```

The AlignmentSubEntityLine type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/35114338-2abb-1913-8c1b-795685a1356d.htm) | Gets or sets the alignment sub-entity group index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/31ee233b-107e-cda3-9a1c-606a71e23b3b.htm) | Gets or sets the alignment sub-entity group subentity index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [Direction](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa77982d-23bf-3b38-543d-ffd7be699d0b.htm) | Gets the direction of AlignmentSubEntityLine. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/893cbc5e-1062-60be-c849-193216e65a7c.htm) | Gets the alignment sub-entity end point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/04fab881-5424-a0b1-3a45-6e44df374005.htm) | Gets the alignment sub-entity ending station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/70e9726f-1b52-535d-9393-45fcbfbde3ca.htm) | Gets or sets the alignment sub-entity length.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [MidPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0ba637f9-fecd-a88b-97a2-323722a4a674.htm) | Gets the AlignmentSubEntityLine middle point coordinate. |
|  | [PassThroughPoint1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/139c7bdf-3c06-1734-7dc9-7756c17c6bb3.htm) | Gets or sets the AlignmentSubEntityLine first pass-through point. |
|  | [PassThroughPoint2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/490989ca-6875-09de-c163-1614d1ecad00.htm) | Gets or sets the AlignmentSubEntityLine second pass-through point. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/33553c2a-1742-a0e5-7ed4-03ab82c9ec8c.htm) | Gets the alignment sub-entity start point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/23294205-6c93-c846-8874-945821cb1241.htm) | Gets the alignment sub-entity starting station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [SubEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2ac42575-705c-3b36-0468-754e006e1b12.htm) | (Overrides [AlignmentSubEntitySubEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/095ca92a-f0c1-211f-f858-3ecd19f51366.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bcc25b83-4c20-c62f-3235-bcb2953b5b2c.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a3f86753-a43f-cf99-9c41-37037de0446d.htm) | (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9c86c2bc-0cfe-1121-d076-6ec7832847be.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
