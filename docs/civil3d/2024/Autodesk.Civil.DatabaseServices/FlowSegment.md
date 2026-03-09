This class encapsulates a single segment of a catchment flow path (represented by the [FlowPath](FlowPath.md) class).

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesFlowSegment\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class FlowSegment : IDisposable
```

#### VB

```
Public Class FlowSegment
	Implements IDisposable
```

#### C++

```
public ref class FlowSegment : IDisposable
```

The FlowSegment type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CrossSectionArea](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f781e071-2c1c-c5f4-c04e-416584a39ac9.htm) | Gets or sets the cross section area of channel flow. |
|  | [FlowType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/31c20b01-03e4-04e9-07b3-6d103a0b7500.htm) | Gets the flow segment type for TR-55 calculation. |
|  | [Index](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eb2cd6b5-4551-dcaf-5cb1-0dbef21eb738.htm) | Gets the index of segment that represents its sequence in the flow path. |
|  | [IsTravelTimeCalculated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0e92138b-e6f4-dd7f-2260-2596b2eb023c.htm) | Gets the bool value indicates whether the existing factors can successfully calculate the travel time. |
|  | [Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/123ad3c9-736e-1e32-fb46-130c77e7ce81.htm) | Gets the length of flow segment. |
|  | [ManningRoughness](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/91396c99-e206-614b-608d-e4db8533d8b8.htm) | Gets or sets the manning roughness factor. |
|  | [Rainfall2yr24hr](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1d9d2e48-390c-69e7-a296-8a5a47183fc5.htm) | Gets or sets the rainfall data of 2-year return period 1-day precipitation accumulation. |
|  | [Slope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/209a65d3-74d0-5b41-3b37-775f8476e7ce.htm) | Gets or sets the slope of flow segment. |
|  | [SurfaceType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ffcd71ac-f4e6-d04e-513c-fb9daff0c43c.htm) | Gets or sets the surface type for Shallow concentration flow calculation. |
|  | [TravelTime](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e55c8b3c-87f1-33bb-7b8d-be1fe983a8c7.htm) | Gets the travel time(hour) calculated by TR-55 method. |
|  | [Velocity](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dd876814-f275-a41c-931d-1a6969f5f137.htm) | Gets the velocity of channel flow. |
|  | [WettedPerimeter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/29ea0959-8f96-c12c-5e0d-8106e2c925c1.htm) | Gets or sets the wetted perimeter of channel flow. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d5df7e9a-a5b3-cb8b-a424-ced79aa3f634.htm) | Releases all resources used by the FlowSegment |
|  | [SetFlowType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c3e3bfd5-7a67-1815-704e-bbf886aa6f52.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
