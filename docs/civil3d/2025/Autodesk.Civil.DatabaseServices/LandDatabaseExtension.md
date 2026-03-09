This extension class extends the interface of the Database object
to provide methods related to Civil 3D Land features.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesLandDatabaseExtension\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public static class LandDatabaseExtension
```

#### VB

```
<ExtensionAttribute>
Public NotInheritable Class LandDatabaseExtension
```

#### C++

```
[ExtensionAttribute]
public ref class LandDatabaseExtension abstract sealed
```

The LandDatabaseExtension type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetCivilAlignmentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eb8151ff-28c3-874b-d32a-c56ec2023a5a.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the alignments in the drawing. |
|  | [GetCivilAlignmentTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0ba39c18-4e85-ebbd-3930-1e7f73ee6778.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the alignment tables in the drawing. |
|  | [GetCivilBridgeIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/26ac3c99-6f6f-8bd2-f495-03034a90cc65.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the bridges in the drawing. |
|  | [GetCivilCatchmentGroups](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9c780dac-5b05-3b29-67c1-cfcb0a827057.htm) |  |
|  | [GetCivilLegendTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a9325c21-0cdc-6e00-1eee-e0feaa7b8bc0.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the legend tables in the drawing. |
|  | [GetCivilParcelSegmentTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/38bccedd-6110-7f23-6db0-4f87db7e69c3.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the parcel segment tables in the drawing. |
|  | [GetCivilParcelTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0ffb80bb-d9ac-4a25-c99f-1696021e3da2.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the parcel tables in the drawing. |
|  | [GetCivilPointTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ab39e173-1d02-949b-2772-2ffae5cdfe17.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the point tables in the drawing. |
|  | [GetCivilSiteIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e0c0236f-c39d-e493-9886-dd2b8ac0e326.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the sites in the drawing. |
|  | [GetCivilSitelessAlignmentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/802be699-b7e7-6e2b-34bf-f773aa58a079.htm) | Returns an ObjectIdCollection containing the ObjectId's of all site-less alignments in the drawing. |
|  | [GetCivilSitelessFeatureLineIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2fcfdcc8-ca0b-0998-1e51-55bbdefa95e3.htm) | Returns an ObjectIdCollection containing the ObjectId's of all site-less feature lines in the drawing. |
|  | [GetCivilSurfaceIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f736a9ea-aeea-8598-bb26-6a86d96c082e.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the surfaces in the drawing. |
|  | [GetCivilViewFrameGroupIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/045b867f-bee5-3c48-93b0-d1d98900ddce.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the view frame groups in the drawing. |

## Remarks

This class extends the interface provide by the Database object to
add methods related to Civil 3D Land features. The methods provided
by this class used to be implemented in the CivilDocument class, which
is now being deprecated.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
