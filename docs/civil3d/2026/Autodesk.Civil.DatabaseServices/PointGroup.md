This class encapsulates a point group in the current drawing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](DBObject.md)\
              Autodesk.Civil.DatabaseServicesPointGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PointGroup : DBObject
```

#### VB

```
Public Class PointGroup
	Inherits DBObject
```

#### C++

```
public ref class PointGroup : public DBObject
```

The PointGroup type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllPointsGroupName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d6534c6-eb3b-45f3-3421-a233eba7384d.htm) | Gets the name of the "\_All Points" point group. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63584645-fed5-889e-d0b2-ce7861855344.htm) | Sets the description of Point Group.  (Overrides [DBObjectDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [ElevationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f87c1d41-3761-a6b9-68b4-ca66a7cee5eb.htm) | Gets the elevation override information for points in the PointGroup. |
|  | [IsAllPointsGroup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b4f2099-f3ab-f50c-340e-9d5d95576b96.htm) | Gets whether the PointGroup is All Points Group. |
|  | [IsElevationOverridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6119cd4b-3165-3c05-b2bc-1ceb87893673.htm) | Gets or sets whether the elevation for points in the PointGroup is overridden. |
|  | [IsLocked](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86766318-c65d-f01b-5d35-e1eb6b9f6e3c.htm) | Gets or sets whether the PointGroup is locked. |
|  | [IsOutOfDate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/640d4971-bae2-b34b-fc0a-e27c66aac6ce.htm) | Gets whether this PointGroup is out-of-date. |
|  | [IsPointLabelStyleOverridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fec4d73e-820b-585e-bfb3-0ef2159ad497.htm) | Gets or sets whether the point label style for points in the PointGroup is overridden. |
|  | [IsPointStyleOverridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c68c62b-6b31-8755-ba87-3abbddd7aead.htm) | Gets or sets whether the point style for points in the PointGroup is overridden. |
|  | [IsRawDescriptionOverridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6bea2f13-9b44-2687-30db-3e01b2d1ae4a.htm) | Gets or sets whether the raw description of points in the PointGroup is overridden. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](DBObject.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d2ee997-8df6-a703-a21d-5c45aa442a6a.htm) | Gets or sets the name for the PointGroup.  (Overrides [DBObjectName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm)) |
|  | [PointLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b230104-a97d-22c0-7bff-008e3c3bd5c6.htm) | Specifies the point label style to be referenced by a point that is created using the description key. |
|  | [PointsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/919b61d3-e912-b609-c458-81e4eb162d9f.htm) | Gets the number of points in the PointGroup. |
|  | [PointStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/487ace1c-6f0e-9f23-83d2-24e28b463bf1.htm) | Specifies what points match this description key during description key matching. |
|  | [RawDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d544c8f-fe48-f63f-a988-ffa44af32beb.htm) | Gets the raw description used for points created by description key for the PointGroup. |
|  | [RawDescriptionOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb91f572-2b32-dfc9-255f-94460b5f15a7.htm) | Gets the raw description override information for points in the PointGroup. |
|  | [UDPClassificationApplyType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4bcb71d8-8719-2fe2-48d2-e6510571fbe4.htm) | Gets an enumeration that specifies how User-Defined Property classifications are applied to the current point group. |
|  | [UDPClassificationName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0a95b47-4dcc-c989-cbeb-9b1ef59bfc5a.htm) | Gets the name of the User-Defined Property classification that is assigned to the current point group. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ApplyDescriptionKeys](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b435b539-44a2-9ad9-fdca-69907e3bda21.htm) | Applies the DescriptionKeys to the points in the PointGroup. |
|  | [ContainsPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57e2c379-a23b-fa8d-943d-c34b6b9d7142.htm) | Gets whether the PointGroup contains a CogoPoint with the given point number. |
|  | [DeletePoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0ba00c9-6b3e-27e2-18f3-aba125f99af3.htm) | Deletes all the points in the PointGroup. |
|  | [GetPendingChanges](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73103dc1-00e1-383e-252d-bd17c18abf5f.htm) | Gets all pending change information for the PointGroup. |
|  | [GetPointNumbers](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d04972d0-ced7-26b3-6bd4-1f09641584af.htm) | Gets an array that contains the point numbers for all COGO points in the PointGroup. |
|  | [GetQuery](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56f6ae30-89c5-91b2-38be-cd79a4809d1b.htm) | Returns the Point Group query object. |
|  | [LockPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/91af2d58-c95e-567b-e6fc-9aeb6c5b1424.htm) | Locks all the points in the PointGroup. |
|  | [SetQuery](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd2ffb01-7cdf-76d6-6c0a-bc21df227a1d.htm) | Sets the Point Group query object. |
|  | [UnlockPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28f83481-5eed-6e6f-3b9e-0a314aea0d19.htm) | Unlocks all the points in the PointGroup. |
|  | [Update](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/527e5bdd-1c27-98fa-65c3-7c2665c7aa98.htm) | Updates the pending changes on the PointGroup object. After the PointGroup is updated, the property IsOutOfDate is false. |
|  | [UseAllClassifications](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9ab72c6-7fbd-848f-24e0-9de88c73cecb.htm) | Applies all the User-Defined Property classifications to the current point group. |
|  | [UseCustomClassification(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/522b16f4-5fc6-4bb9-2b74-6a27eccd4d0c.htm) | Applies a custom User-Defined Property classification by name to the current point group. |
|  | [UseCustomClassification(UDPClassification)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd43f6e1-6587-402a-d7fc-05546cfd4bac.htm) | Applies a custom User-Defined Property classification to the current point group. |
|  | [UseNoneClassification](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/552f3422-2c55-124e-2b3d-91ac00a698a4.htm) | Sets the User-Defined Property classification for the current point group to "none". |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
