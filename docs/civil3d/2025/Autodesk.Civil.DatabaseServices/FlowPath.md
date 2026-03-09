This class encapsulates a catchment flow path.
A flow path defines the path that water travels in the catchment between the hydraulically most distant point in the catchment and the discharge point.
A FlowPath is made up of one or more [FlowSegment](FlowSegment.md) objects.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesFlowPath\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class FlowPath
```

#### VB

```
Public Class FlowPath
```

#### C++

```
public ref class FlowPath
```

The FlowPath type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [FlowSegmentCount](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e39af839-1b61-1603-0f74-08c382a5a459.htm) | Gets the number of FlowSegments in the FlowPath. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddSegment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ac5c33fd-5d6b-4ce1-0cd6-82cc79999719.htm) | Break an existing segment and add a new flow segment. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0dc1799b-9432-56be-82ab-d8a3eeafb56f.htm) | Deletes FlowPath, and reset TOC data. |
|  | [GetFlowSegmentAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/01de62c3-61fe-5266-52fb-4200efffdbd7.htm) | Gets a FlowSegment by index from the FlowPath. |
|  | [GetPath](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d97ca813-8e19-21f9-637f-8163a6206827.htm) | Gets the vertices of FlowPath. |
|  | [RemoveSegment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/475184cc-93f5-c782-ecb4-2ce0305afa74.htm) | Remove a flow segment definition by index. |
|  | [SetPath](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cc832898-0180-0d4c-d822-b055e45a35e2.htm) | Sets the vertices of FlowPath. |
|  | [SetPathFromSurface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/72dcf988-77e3-5b96-7190-5639f28dee03.htm) | Calculate and set the path that flow from the input point to the discharge point along the surface. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
