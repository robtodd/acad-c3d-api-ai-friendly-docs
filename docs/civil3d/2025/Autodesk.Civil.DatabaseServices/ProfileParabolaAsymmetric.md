The ProfileParabolaAsymmetric class.
This class represents an ProfileEntity made up of a asymmetric parabola.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    [Autodesk.Civil.DatabaseServicesProfileEntity](ProfileEntity.md)\
      Autodesk.Civil.DatabaseServicesProfileParabolaAsymmetric\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class ProfileParabolaAsymmetric : ProfileEntity
```

#### VB

```
Public Class ProfileParabolaAsymmetric
	Inherits ProfileEntity
```

#### C++

```
public ref class ProfileParabolaAsymmetric : public ProfileEntity
```

The ProfileParabolaAsymmetric type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AsymmetricLength1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5034dcc6-24f7-1e9e-b1ac-242a69e5e7f4.htm) | Gets or sets the length of the parabola in. |
|  | [AsymmetricLength2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d2856ccd-692c-d6fc-33ba-d33f2aba8962.htm) | Gets or sets the length of the parabola out. |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7a346166-965f-db2d-fd0a-a85feb306336.htm) | Gets the entity constraint of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44f97e04-1303-58c2-1349-67a7f1d8102d.htm) | Gets the construction constraint of the profile entity(by CurveLength, Radius etc.) In UI it is shown as Constraint Type Desc.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [CurveType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9e6edb1d-d76b-cbb7-926c-f99185cb5cd7.htm) | Gets the curve type, crest or sag. |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/638ff232-9dda-0710-4db7-c5af19062c12.htm) | Gets the curve end elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/938583cf-6916-0d0e-33bb-cc891cc81466.htm) | Gets the curve end station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2584281a-48db-0905-ddd7-ef65d719fd20.htm) | Gets the ID of the profile entity that follows the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0aa3d91e-41d4-61b7-a8ad-719ddfd91983.htm) | Gets the ID of the profile entity that precedes the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afcd0593-9f83-2d19-3900-9c0b0bb09b56.htm) | Gets the identifier of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bee2167-0211-0e95-5fc9-7ac1255681c1.htm) | (Overrides [ProfileEntityEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20c1eb50-03c0-81bb-ceba-04cb360b3cc3.htm)) |
|  | [GradeChange](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1e95ec89-61e3-897f-3e54-f86d23d90fc8.htm) | Gets the A value (Grade Change) between the end point and start point. |
|  | [GradeIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6933de41-d86f-4537-0f8b-65cb9d635937.htm) | Gets the grade at the start point. |
|  | [GradeOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4cdd0ef4-ddb7-f48d-1a40-42d4511e6db9.htm) | Gets the grade at the end point. |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75c9f8e3-e085-e09c-8b36-c3d58028204d.htm) | Returns the highest speed in the station range.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [HighLowPointElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/71e3b2da-b691-5720-dd50-1d8415803348.htm) | Gets the elevation value of the high/low point of the curve. |
|  | [HighLowPointStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8b9a4bc9-9c10-4238-3886-7dc15ef6c94b.htm) | Gets the station value of the high/low point of the curve. |
|  | [K](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e55e2fca-c136-2a6e-f6c6-ab0d9171b048.htm) | Gets or sets the K value (Curve Coefficient) of the curve. |
|  | [Length](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/63f3719d-2d8d-caea-efc9-092fa9f64e04.htm) | Gets or sets the curve length.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueHSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6cd57555-400f-3c88-e027-fb1f2c47a220.htm) | Gets the minimum K value for headlight sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValuePSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/815f7b64-6b06-ac66-4c2d-63e635c1ad2e.htm) | Gets the minimum K value for passing sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueSSD](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce376686-59f7-4462-427c-c439ea8a10da.htm) | Gets the minimum K value for stopping sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [PVIElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c222257-a0e8-6772-412e-f9c70e0f0fda.htm) | Gets the elevation value of the PVI this curve is associated with. |
|  | [PVIStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c331336d-c627-02da-e585-049c26660787.htm) | Gets the station value of the PVI this curve is associated with. |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5eb1a6ce-f57f-c909-fe72-ce7c0842104e.htm) | Gets the curve start elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69058151-5f15-b0c7-99b4-ebe255ca4874.htm) | Gets the curve start station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [TangentOffsetAtPVI](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6949d498-9548-64d7-ab25-ebf463d3c0c5.htm) | Gets the tangent offset value at the PVI the curve is associated with. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/40f259f4-3cfa-b00c-ccab-3167c1295410.htm) | Gets the collection of applicable design checks.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db5b0b5c-94b3-528d-31a2-1e0d899a74cf.htm) | Validate a specific design check on this entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
