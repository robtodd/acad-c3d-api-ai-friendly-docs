The ProfileCircular class.
This class represents an ProfileEntity made up of a circular curve.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    [Autodesk.Civil.DatabaseServicesProfileEntity](ProfileEntity.md)\
      Autodesk.Civil.DatabaseServicesProfileCircular\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class ProfileCircular : ProfileEntity
```

#### VB

```
Public Class ProfileCircular
	Inherits ProfileEntity
```

#### C++

```
public ref class ProfileCircular : public ProfileEntity
```

The ProfileCircular type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7a346166-965f-db2d-fd0a-a85feb306336.htm) | Gets the entity constraint of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44f97e04-1303-58c2-1349-67a7f1d8102d.htm) | Gets the construction constraint of the profile entity(by CurveLength, Radius etc.) In UI it is shown as Constraint Type Desc.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [CurveType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/531fdf5c-1cbd-7819-e524-5ae4248ae3cb.htm) | Gets the curve type, crest or sag. |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/638ff232-9dda-0710-4db7-c5af19062c12.htm) | Gets the curve end elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/938583cf-6916-0d0e-33bb-cc891cc81466.htm) | Gets the curve end station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2584281a-48db-0905-ddd7-ef65d719fd20.htm) | Gets the ID of the profile entity that follows the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0aa3d91e-41d4-61b7-a8ad-719ddfd91983.htm) | Gets the ID of the profile entity that precedes the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afcd0593-9f83-2d19-3900-9c0b0bb09b56.htm) | Gets the identifier of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cebb4fcc-f3dc-6c55-420e-707cd320c7bc.htm) | (Overrides [ProfileEntityEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20c1eb50-03c0-81bb-ceba-04cb360b3cc3.htm)) |
|  | [GradeChange](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/229ca7e7-7131-1fb5-0a3f-4049d18272b2.htm) | Gets the A value (Grade Change) between the end point and start point. |
|  | [GradeIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ddaf99be-3e0a-72f9-e7bd-7e727c1526c0.htm) | Gets the grade at the start point. |
|  | [GradeOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0757f504-9a73-368e-1adf-d68e9f8c5ac2.htm) | Gets the grade at the end point. |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75c9f8e3-e085-e09c-8b36-c3d58028204d.htm) | Returns the highest speed in the station range.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [HighLowPointElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6a6490dc-66bd-9069-c334-35122637cc67.htm) | Gets the elevation value of the high/low point of the curve. |
|  | [HighLowPointStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ae1525f6-58e3-eb0b-2498-5e6236b7cdaf.htm) | Gets the station value of the high/low point of the curve. |
|  | [K](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8e61ed3d-afc1-c589-58c0-7b0f770e79a8.htm) | Gets or sets the K value (Curve Coefficient) of the curve. |
|  | [Length](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/63f3719d-2d8d-caea-efc9-092fa9f64e04.htm) | Gets or sets the curve length.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [M](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d29344b2-b584-100e-2b39-f64af8cb5d06.htm) | Gets or sets the M value of the curve. |
|  | [MinimumKValueHSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6cd57555-400f-3c88-e027-fb1f2c47a220.htm) | Gets the minimum K value for headlight sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValuePSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/815f7b64-6b06-ac66-4c2d-63e635c1ad2e.htm) | Gets the minimum K value for passing sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueSSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce376686-59f7-4462-427c-c439ea8a10da.htm) | Gets the minimum K value for stopping sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [PVIElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/558728e1-6f10-5476-fffc-4442e05aaa73.htm) | Gets the elevation value of the PVI this curve is associated with. |
|  | [PVIStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/79a4540a-a30c-a6bd-27fd-64bbc6bd90ad.htm) | Gets the station value of the PVI this curve is associated with. |
|  | [Radius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/241509e8-49b6-ef86-3ffe-306bf787ccb6.htm) | Gets or sets the radius of the curve. |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5eb1a6ce-f57f-c909-fe72-ce7c0842104e.htm) | Gets the curve start elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69058151-5f15-b0c7-99b4-ebe255ca4874.htm) | Gets the curve start station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [TangentOffsetAtPVI](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d1d98cbe-5dfb-0e33-757c-aba7d74979ba.htm) | Gets the tangent offset value at the PVI the curve is associated with. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/40f259f4-3cfa-b00c-ccab-3167c1295410.htm) | Gets the collection of applicable design checks.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db5b0b5c-94b3-528d-31a2-1e0d899a74cf.htm) | Validate a specific design check on this entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
