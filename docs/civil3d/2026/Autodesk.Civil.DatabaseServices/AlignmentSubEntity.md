The alignment subentity class. This class represents the basic drawing components that
make up an alignment entity.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesAlignmentSubEntity\
        [Autodesk.Civil.DatabaseServicesAlignmentSubEntityArc](AlignmentSubEntityArc.md)\
        [Autodesk.Civil.DatabaseServicesAlignmentSubEntityLine](AlignmentSubEntityLine.md)\
        [Autodesk.Civil.DatabaseServicesAlignmentSubEntitySpiral](AlignmentSubEntitySpiral.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class AlignmentSubEntity : DisposableWrapper
```

#### VB

```
Public MustInherit Class AlignmentSubEntity
	Inherits DisposableWrapper
```

#### C++

```
public ref class AlignmentSubEntity abstract : public DisposableWrapper
```

The AlignmentSubEntity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/35114338-2abb-1913-8c1b-795685a1356d.htm) | Gets or sets the alignment sub-entity group index. |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31ee233b-107e-cda3-9a1c-606a71e23b3b.htm) | Gets or sets the alignment sub-entity group subentity index. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/893cbc5e-1062-60be-c849-193216e65a7c.htm) | Gets the alignment sub-entity end point coordinate. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04fab881-5424-a0b1-3a45-6e44df374005.htm) | Gets the alignment sub-entity ending station. |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70e9726f-1b52-535d-9393-45fcbfbde3ca.htm) | Gets or sets the alignment sub-entity length. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33553c2a-1742-a0e5-7ed4-03ab82c9ec8c.htm) | Gets the alignment sub-entity start point coordinate. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/23294205-6c93-c846-8874-945821cb1241.htm) | Gets the alignment sub-entity starting station. |
|  | [SubEntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/095ca92a-f0c1-211f-f858-3ecd19f51366.htm) | Gets the alignment sub-entity type. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcc25b83-4c20-c62f-3235-bcb2953b5b2c.htm) | Gets the collection of applicable design checks. |
|  | [Equals](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3f86753-a43f-cf99-9c41-37037de0446d.htm) | (Overrides DisposableWrapper.Equals(Object)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9c86c2bc-0cfe-1121-d076-6ec7832847be.htm) | Validate a specific design check on this entity. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
