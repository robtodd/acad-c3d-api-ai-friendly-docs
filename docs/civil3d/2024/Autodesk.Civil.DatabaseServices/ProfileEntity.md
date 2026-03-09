The abstract class of profile entity. ProfileEntity has four derived classes: ProfileLine, ProfileAsymmetric, ProfileCircular,
and ProfileParabolic.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    Autodesk.Civil.DatabaseServicesProfileEntity\
      [Autodesk.Civil.DatabaseServicesProfileCircular](ProfileCircular.md)\
      [Autodesk.Civil.DatabaseServicesProfileParabolaAsymmetric](ProfileParabolaAsymmetric.md)\
      [Autodesk.Civil.DatabaseServicesProfileParabolaSymmetric](ProfileParabolaSymmetric.md)\
      [Autodesk.Civil.DatabaseServicesProfileTangent](ProfileTangent.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class ProfileEntity : [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

#### VB

```
Public MustInherit Class ProfileEntity
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

#### C++

```
public ref class ProfileEntity abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

The ProfileEntity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7a346166-965f-db2d-fd0a-a85feb306336.htm) | Gets the entity constraint of the profile entity. |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/44f97e04-1303-58c2-1349-67a7f1d8102d.htm) | Gets the construction constraint of the profile entity(by CurveLength, Radius etc.) In UI it is shown as Constraint Type Desc. |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/638ff232-9dda-0710-4db7-c5af19062c12.htm) | Gets the curve end elevation. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/938583cf-6916-0d0e-33bb-cc891cc81466.htm) | Gets the curve end station. |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2584281a-48db-0905-ddd7-ef65d719fd20.htm) | Gets the ID of the profile entity that follows the current entity. |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0aa3d91e-41d4-61b7-a8ad-719ddfd91983.htm) | Gets the ID of the profile entity that precedes the current entity. |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/afcd0593-9f83-2d19-3900-9c0b0bb09b56.htm) | Gets the identifier of the profile entity. |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/20c1eb50-03c0-81bb-ceba-04cb360b3cc3.htm) | Gets the profile entity type, either Tangent, Circular, ParabolaSymmetric or ParabolaAsymmetric |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75c9f8e3-e085-e09c-8b36-c3d58028204d.htm) | Returns the highest speed in the station range. |
|  | [Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/63f3719d-2d8d-caea-efc9-092fa9f64e04.htm) | Gets or sets the curve length. |
|  | [MinimumKValueHSD](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6cd57555-400f-3c88-e027-fb1f2c47a220.htm) | Gets the minimum K value for headlight sight distance. |
|  | [MinimumKValuePSD](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/815f7b64-6b06-ac66-4c2d-63e635c1ad2e.htm) | Gets the minimum K value for passing sight distance. |
|  | [MinimumKValueSSD](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce376686-59f7-4462-427c-c439ea8a10da.htm) | Gets the minimum K value for stopping sight distance. |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5eb1a6ce-f57f-c909-fe72-ce7c0842104e.htm) | Gets the curve start elevation. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/69058151-5f15-b0c7-99b4-ebe255ca4874.htm) | Gets the curve start station. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/40f259f4-3cfa-b00c-ccab-3167c1295410.htm) | Gets the collection of applicable design checks. |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/db5b0b5c-94b3-528d-31a2-1e0d899a74cf.htm) | Validate a specific design check on this entity. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
