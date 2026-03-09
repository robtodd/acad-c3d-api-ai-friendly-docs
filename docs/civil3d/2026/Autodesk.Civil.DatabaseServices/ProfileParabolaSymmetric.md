This class represents an ProfileEntity made up of a symmetric parabola.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    [Autodesk.Civil.DatabaseServicesProfileEntity](ProfileEntity.md)\
      Autodesk.Civil.DatabaseServicesProfileParabolaSymmetric\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class ProfileParabolaSymmetric : ProfileEntity
```

#### VB

```
Public Class ProfileParabolaSymmetric
	Inherits ProfileEntity
```

#### C++

```
public ref class ProfileParabolaSymmetric : public ProfileEntity
```

The ProfileParabolaSymmetric type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a346166-965f-db2d-fd0a-a85feb306336.htm) | Gets the entity constraint of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/44f97e04-1303-58c2-1349-67a7f1d8102d.htm) | Gets the construction constraint of the profile entity(by CurveLength, Radius etc.) In UI it is shown as Constraint Type Desc.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [CurveType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f496388-5d8b-f218-fafe-6803d6d7866e.htm) | Gets the curve type, crest or sag. |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/638ff232-9dda-0710-4db7-c5af19062c12.htm) | Gets the curve end elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/938583cf-6916-0d0e-33bb-cc891cc81466.htm) | Gets the curve end station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2584281a-48db-0905-ddd7-ef65d719fd20.htm) | Gets the ID of the profile entity that follows the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0aa3d91e-41d4-61b7-a8ad-719ddfd91983.htm) | Gets the ID of the profile entity that precedes the current entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/afcd0593-9f83-2d19-3900-9c0b0bb09b56.htm) | Gets the identifier of the profile entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03e08196-277e-c979-6a80-e0fd40d8caca.htm) | (Overrides [ProfileEntityEntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20c1eb50-03c0-81bb-ceba-04cb360b3cc3.htm)) |
|  | [GradeAtThroughPoint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fadfda97-e6de-81f9-edca-01d2a9472fe8.htm) | Gets or sets the grade value of the first pass-through point. |
|  | [GradeAtThroughPoint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d8c070a6-902d-904d-b2ce-508635250b44.htm) | Gets or sets the grade value of the second pass-through point. |
|  | [GradeChange](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef659ee5-0d2d-dd3b-351f-256031769699.htm) | Gets the A value (Grade Change) between the end point and start point. |
|  | [GradeIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c96e9d95-cf93-5d60-23ce-94ff37d053df.htm) | Gets the grade at the start point. |
|  | [GradeOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c1a5cd7-353d-fc41-0c97-f8f40866783f.htm) | Gets the grade at the end point. |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/75c9f8e3-e085-e09c-8b36-c3d58028204d.htm) | Returns the highest speed in the station range.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [HighLowPointElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/893d83e7-dfad-fb29-e8c4-69759587a59f.htm) | Gets the elevation value of the high/low point of the curve. |
|  | [HighLowPointStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/631aa653-b51d-73c5-c9c5-6a9d65ea5092.htm) | Gets the station value of the high/low point of the curve. |
|  | [K](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e426dcf5-9f3e-db0a-bf80-86f5a525f9ac.htm) | Gets or sets the K value (Curve Coefficient) of the curve. |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63f3719d-2d8d-caea-efc9-092fa9f64e04.htm) | Gets or sets the curve length.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [M](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ec386cc-bc48-2004-7ca5-b5fcc2abfe0b.htm) | Gets the M value of the curve. |
|  | [MinimumKValueHSD](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6cd57555-400f-3c88-e027-fb1f2c47a220.htm) | Gets the minimum K value for headlight sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValuePSD](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/815f7b64-6b06-ac66-4c2d-63e635c1ad2e.htm) | Gets the minimum K value for passing sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [MinimumKValueSSD](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce376686-59f7-4462-427c-c439ea8a10da.htm) | Gets the minimum K value for stopping sight distance.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [PVIElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf945b08-25bd-5bae-4e24-34090438ed6b.htm) | Gets the elevation value of the PVI this curve is associated with. |
|  | [PVIStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a68a322d-348e-f017-c7fd-903a5c11db02.htm) | Gets the station value of the PVI this curve is associated with. |
|  | [Radius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d3933c7a-ae2a-c1fc-cba5-f4042e027639.htm) | Gets or sets the radius of the curve. |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5eb1a6ce-f57f-c909-fe72-ce7c0842104e.htm) | Gets the curve start elevation.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69058151-5f15-b0c7-99b4-ebe255ca4874.htm) | Gets the curve start station.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [TangentOffsetAtPVI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba4b8654-9bba-b5a5-de74-11bec2db523b.htm) | Gets the tangent offset value at the PVI the curve is associated with. |
|  | [ThroughPoint1Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4151f5c4-2e3a-5d0f-ac12-70f78683a555.htm) | Gets or sets the elevation value of the first pass-through point. |
|  | [ThroughPoint1Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6fb4bc1d-be3e-73cb-0d8c-5c100035c545.htm) | Gets or sets the station value of the first pass-through point. |
|  | [ThroughPoint2Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc08354e-48de-bc80-5e82-a732551fd9c3.htm) | Gets or sets the elevation value of the second pass-through point. |
|  | [ThroughPoint2Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72e7d604-c2c1-2259-abcf-fb34064e17f3.htm) | Gets or sets the station value of the second pass-through point. |
|  | [ThroughPoint3Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56c7a2a8-0b56-af35-1746-6edeced17d06.htm) | Gets or sets the elevation value of the third pass-through point. |
|  | [ThroughPoint3Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b51fe36-a872-19f7-a451-495710fb02d6.htm) | Gets or sets the station value of the third pass-through point. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40f259f4-3cfa-b00c-ccab-3167c1295410.htm) | Gets the collection of applicable design checks.  (Inherited from [ProfileEntity](ProfileEntity.md)) |
|  | [GetHeadlightSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/287c96eb-8cda-cf56-c3de-8c664ff5f3a6.htm) | Gets the headlight sight distance with the given headlight angle and headlight height. |
|  | [GetPassingSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02170726-9662-177c-1250-41f39cc323f2.htm) | Gets the passing sight distance with the given eye height and object height. |
|  | [GetStoppingSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a7fd3a-0749-73c1-fec5-a4322bb6b537.htm) | Gets the stopping sight distance with the given eye height and object height. |
|  | [SetHeadlightSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5de57fff-e34c-e717-efbe-644c43195de8.htm) | Sets the headlight sight distance with the given headlight angle and headlight height. |
|  | [SetPassingSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/daef19ca-f80b-c2f0-fbf3-5822030c712c.htm) | Sets the passing sight distance with the given eye height and object height. |
|  | [SetStoppingSightDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba00cb59-317e-f63f-9be6-fabbe09e4e33.htm) | Sets the stopping sight distance with the given eye height and object height. |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db5b0b5c-94b3-528d-31a2-1e0d899a74cf.htm) | Validate a specific design check on this entity.  (Inherited from [ProfileEntity](ProfileEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
