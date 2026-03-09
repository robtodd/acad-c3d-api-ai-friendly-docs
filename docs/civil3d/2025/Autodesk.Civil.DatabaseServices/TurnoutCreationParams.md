Encapsulates the parameters that are necessary to create turnout.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesTurnoutCreationParams\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class TurnoutCreationParams
```

#### VB

```
Public Class TurnoutCreationParams
```

#### C++

```
public ref class TurnoutCreationParams
```

The TurnoutCreationParams type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [TurnoutCreationParams](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/27523a88-cacb-2b05-c0f9-041353e3f6a4.htm) | Constructor. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CatalogId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4f2a1a72-8fc4-7da5-305c-8c5f71ee87c9.htm) | Gets or sets the catalog id for the turnout |
|  | [CustomParameterValues](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/679b226e-1eac-48b9-c101-2a9296cf4a2f.htm) | Gets or sets custom parameters of the turnout If parameter type is string or enum, its value must be in string type If parameter type is number, its value must be in double type |
|  | [InsertionPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5614dc16-667b-b9fb-b8bb-16ba45636fd9.htm) | Gets or sets the insertion point of the turnout |
|  | [InsertionPointEntry](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/55cd24a7-6ef9-f83e-8008-8b1fbb3bed88.htm) | Gets or sets the insertion point entry of the turnout |
|  | [IsCreateDivertedProfiles](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dc47d329-6b73-e310-5642-b8553b5f7d01.htm) | Gets or sets if need create diverted profiles for turnout alignments |
|  | [MainAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/af7f5070-4ef8-48c8-cb76-eb9e3ad04b6c.htm) | Gets or sets the main alignment id of the turnout |
|  | [MainProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b274b24d-f079-39a5-b7e3-971e22ab3a8b.htm) | Gets or sets the main profile id of the turnout |
|  | [ReferenceStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9b2977dd-1030-9c1e-6140-bacf615163c5.htm) | Gets or sets the reference station of the turnout on main alignment |
|  | [TurnoutDirection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f2148def-2184-cbe3-490c-dddb3d4cd121.htm) | Gets or sets the direction of the turnout relative to the alignment direction. |
|  | [TurnoutModelName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/061d6e2a-b3bf-937e-e950-1cc6c50d4ce7.htm) | Gets or sets the model name of the turnout |
|  | [TurnoutSide](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f5874cef-5c47-0f66-95df-ed20718bea0a.htm) | Gets or sets the side of the turnout relative to the alignment direction. |
|  | [TurnoutTypeName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/39c19f0c-4686-f9d5-01e4-241abd16694f.htm) | Gets or sets the type global name of the turnout |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddMergedAlignment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c95fea2-ab70-83a8-fbb6-43bb89ea0618.htm) | Gets or sets the alignment for one entry which will be merged into If alignmentId is null, diverted alignment for this entry will be removed. |
|  | [AddMergedProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd68dceb-0816-7346-f1a9-b8b27737e51a.htm) | Gets or sets the profile for one entry which will be merged into If profileId is null, diverted profile for this entry will be removed. |
|  | [ClearMergedAlignment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8d4d4c37-bdcf-49bf-a091-cf69180d3112.htm) | Clear merged alignments for all entries |
|  | [ClearMergedProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ff3d79f9-10c0-fadb-302f-96a5724d3130.htm) | Clear merged profiles for all entries |
|  | [CreateDivertedAlignment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c51a21ca-174d-a980-7372-bafd47cc054c.htm) | Gets the flag to create diverted alignment or not for one entry |
|  | [CreateDivertedProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/97b23737-a385-2e73-30cf-0d5707f21506.htm) | Gets the flag to create diverted profile or not for one entry |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
