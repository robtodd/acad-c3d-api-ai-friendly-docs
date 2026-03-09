This class represents an ProfileEntity made up of a single tangent.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    [Autodesk.Civil.DatabaseServicesProfileEntity](ProfileEntity.md)\
      Autodesk.Civil.DatabaseServicesProfileTangent\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class ProfileTangent : ProfileEntity
```

#### VB

```
Public Class ProfileTangent
	Inherits ProfileEntity
```

#### C++

```
public ref class ProfileTangent : public ProfileEntity
```

The ProfileTangent type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7a346166-965f-db2d-fd0a-a85feb306336.htm) | Gets the entity constraint of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44f97e04-1303-58c2-1349-67a7f1d8102d.htm) | Gets the construction constraint of the profile entity(by CurveLength, Radius etc.) In UI it is shown as Constraint Type Desc.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/638ff232-9dda-0710-4db7-c5af19062c12.htm) | Gets the curve end elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/938583cf-6916-0d0e-33bb-cc891cc81466.htm) | Gets the curve end station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2584281a-48db-0905-ddd7-ef65d719fd20.htm) | Gets the ID of the profile entity that follows the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0aa3d91e-41d4-61b7-a8ad-719ddfd91983.htm) | Gets the ID of the profile entity that precedes the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afcd0593-9f83-2d19-3900-9c0b0bb09b56.htm) | Gets the identifier of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4fc4151f-98d0-4cc9-47bd-7c6c0dcbee59.htm) | Gets the profile entity type.  (Overrides [ProfileEntityEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20c1eb50-03c0-81bb-ceba-04cb360b3cc3.htm)) |
|  | [Grade](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7847697c-d74c-2b63-3d71-38e33c468181.htm) | Gets the tangent grade. |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75c9f8e3-e085-e09c-8b36-c3d58028204d.htm) | Returns the highest speed in the station range.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/63f3719d-2d8d-caea-efc9-092fa9f64e04.htm) | Gets or sets the curve length.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueHSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6cd57555-400f-3c88-e027-fb1f2c47a220.htm) | Gets the minimum K value for headlight sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValuePSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/815f7b64-6b06-ac66-4c2d-63e635c1ad2e.htm) | Gets the minimum K value for passing sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueSSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce376686-59f7-4462-427c-c439ea8a10da.htm) | Gets the minimum K value for stopping sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5eb1a6ce-f57f-c909-fe72-ce7c0842104e.htm) | Gets the curve start elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69058151-5f15-b0c7-99b4-ebe255ca4874.htm) | Gets the curve start station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [ThroughPoint1Elevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/54e6a8cd-165a-f491-3ff8-9132666deb66.htm) | Gets or sets the elevation value of the first pass-through point. |
|  | [ThroughPoint1Station](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f1c0182e-8d71-59bb-a74d-b73adf169b83.htm) | Gets or sets the station value of the first pass-through point. |
|  | [ThroughPoint2Elevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f48e44c4-9a86-8e67-a0be-e8734ac636fd.htm) | Gets or sets the elevation value of the second pass-through point. |
|  | [ThroughPoint2Station](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/702c552d-0619-4907-f784-b2c68c71d944.htm) | Gets or sets the station value of the second pass-through point. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/40f259f4-3cfa-b00c-ccab-3167c1295410.htm) | Gets the collection of applicable design checks.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db5b0b5c-94b3-528d-31a2-1e0d899a74cf.htm) | Validate a specific design check on this entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
