In a profile, the point where the lines formed by two tangent entities meet, whether the entities meet or not (the "Point of Vertical Intersection").

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    Autodesk.Civil.DatabaseServicesProfilePVI\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class ProfilePVI : [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

#### VB

```
Public Class ProfilePVI
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

#### C++

```
public ref class ProfilePVI : public [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
```

The ProfilePVI type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e9ccdf2a-b01a-848f-e1c5-a3178b611853.htm) | Gets or sets the elevation value of the PVI. |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2c9064a3-2e82-8689-0d16-e1f4c358059d.htm) | Gets the ID of the profile entity that follows the current entity. |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b1a66ec4-a191-05f7-e07d-2c1d012f2faf.htm) | Gets the ID of the profile entity that precedes the current entity. |
|  | [GradeIn](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7b8cdf6b-d029-1829-4b00-84e503764051.htm) | Gets or sets the grade of the curve into the PVI. |
|  | [GradeOut](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c0dfabc4-6b68-c63b-3034-b873dcda100c.htm) | Gets or sets the grade of the curve out of the PVI. |
|  | [HeadlightSightDistance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9a405c27-6164-551b-86e1-8d2a916aee2c.htm) | Gets or sets the headlight sight distance of the sag parabolic curve. |
|  | [PassingSightDistance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/97d45312-3a3e-b8c9-e43b-1a0187a2c953.htm) | Gets or sets the passing sight distance of the crest parabolic curve. |
|  | [PVIType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d4f9fb2b-4f44-5110-52ff-56aecfc4c0d4.htm) | Gets the type of subentity at the PVI. |
|  | [RawStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d09efbf0-b6b3-ca77-6633-a86b0d677861.htm) | Gets or sets the raw station value of the PVI. |
|  | [Station](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8efec623-2232-aa34-0beb-980f706ae4be.htm) | **Obsolete.**  Gets or sets the station value of the PVI. |
|  | [StoppingSightDistance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f6ece496-9fe8-209f-b9d7-0293e84d0547.htm) | Gets or sets the stopping sight distance of the crest parabolic curve. |
|  | [VerticalCurve](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b5a201c0-bbaa-a82f-5ae7-6fd891441a77.htm) | Gets the vertical curve object at the PVI. |

## Example

####

```
1//  Find the PVI close to station 1000 elevation -70.
2ProfilePVI oProfilePVI = oProfile.PVIs.GetPVIAt(1000, -70);
3ed.WriteMessage("PVI closest to station 1000 is at station: {0}", oProfilePVI.Station);
4// Add another PVI and slightly adjust its elevation.
5oProfilePVI = oProfile.PVIs.AddPVI(607.4, -64.3);
6oProfilePVI.Elevation -= 2.0;
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
