The PressureNetwork PipeRun class.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPressurePipeRun\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePipeRun
```

#### VB

```
Public NotInheritable Class PressurePipeRun
```

#### C++

```
public ref class PressurePipeRun sealed
```

The PressurePipeRun type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7bf8c9a0-b64d-2dc2-eb15-e69509a16631.htm) | Gets the object id of Autodesk.Civil.DatabaseServices.Alignment that is used as horizontal path. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c01aea9a-13a0-bf6d-8b42-d1e3704093bd.htm) | Gets or sets the PipeRun's name. |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2e4c2ba-c962-9fcc-be77-33b306a00a47.htm) | Gets the object id of Autodesk.Civil.DatabaseServices.Profile that is used as vertical path. |
|  | [ReferenceProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e57d9777-5907-7966-7534-a1a4ca7449f3.htm) | Gets the object id of Autodesk.Civil.DatabaseServices.Profile that is used as reference profile. |
|  | [VerticalOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/108df407-bef7-c62f-66ea-2ad4e8ed00f2.htm) | Gets the offset value of the pipe run offsets from the reference profile. |
|  | [VerticalOffsetType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/473a054a-f22b-8ada-10cf-eca2d8f11e88.htm) | Gets the type of how the parts follow the vertical path (profile). |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddBendByPI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64469421-a9e6-b42a-6c5d-1e27d98f3252.htm) | Adds a bend by adding a PI to pipe run path with a specified point. |
|  | [AddVerticalBendByPVI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5e4d6a8-f008-c716-1d30-f6ab535bf37e.htm) | Adds a vertical bend by PVI to pipe run profile with specified station and elevation. If there is no PVI at specified station and elevation, will add a new PVI to pipe run profile. |
|  | [Break](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a420ba2-5033-3746-de86-61ec6c5c9309.htm) | Breaks the pipe run at a specified point and separate a new pipe run from it. |
|  | [FollowProfile(ObjectId, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ee2c18a-c636-b6cc-3ea2-392f6803a96b.htm) | Makes the pipe run follow a specified profile. |
|  | [FollowProfile(ObjectId, PressurePipeRunVerticalOffsetType, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e9e6f204-09d9-9925-2cd5-97d56c1a83dc.htm) | Makes the pipe run follow a specified profile. |
|  | [GetPartIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/550ad292-0414-84d9-bea7-166d032bc0cf.htm) | Gets the objectId collection of all parts (pipe/fitting/appurtenance) belonging to this pipe run. |
|  | [Merge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bab986e5-0fd2-a271-c755-54bafb6c7217.htm) | Merges a specified pipe run into the pipe run. |
|  | [RemoveBendByPI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5565c61b-a224-9278-297b-847c082d1720.htm) | Removes a bend by removing a PI from pipe run path with a specified nearby point. |
|  | [RemoveVerticalBendByPVI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b735f97-694b-291d-0d4e-c5f0dc370fe7.htm) | Removes a vertical bend by removing a PVI from pipe run profile with specified station and elevation. |
|  | [ResetReferenceProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f3115b1-b93c-b9df-bde4-63c828fd5a1f.htm) | Resets the reference profile to break relationship with the pipe run. |
|  | [SetVerticalOffsetType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1d58586-6a37-cae0-1465-02ef5174d2bc.htm) | Sets the type of how the parts follow the vertical path (profile). |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
