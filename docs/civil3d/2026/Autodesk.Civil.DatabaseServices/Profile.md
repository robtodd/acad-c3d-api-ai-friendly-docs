A record of elevation against distance along a horizontal Alignment or other line. Profiles are used to visualize the terrain
along a route of interest, such as a proposed road, or simply to show how the elevation changes across a particular region.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesFeature](Feature.md)\
                      Autodesk.Civil.DatabaseServicesProfile\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Profile : Feature
```

#### VB

```
Public NotInheritable Class Profile
	Inherits Feature
```

#### C++

```
public ref class Profile sealed : public Feature
```

The Profile type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/831fbb9d-baf1-4088-1ee9-06e634ef2c44.htm) | Gets the object id of the corresponding alignment for the profile. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [DataSourceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00103bb7-55cc-561d-50f2-e3640d1290de.htm) | Gets the object id of object that is associated with the profile. |
|  | [DataSourceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b147129e-9913-1303-5ba0-dcd1b124b52d.htm) | Gets the name of object that is associated with the profile. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DesignCheckSetId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf023a45-4214-880f-fa8f-04cb91da4730.htm) | Gets the object id of design check set that is used in the profile. |
|  | [DesignCheckSetName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c66e1358-20fd-cf4a-4bb0-1fad171b79ac.htm) | Gets the name of of design check set that is used in the profile. |
|  | [DesignSpeedBased](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/adfa70a6-d65e-e8dc-baff-b53a19df77c4.htm) | Gets or sets whether the design is speed-based. |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ElevationMax](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6eec268-96a3-ae42-2a2a-21409e439255.htm) | Gets the maximum elevation value on the profile. |
|  | [ElevationMin](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0800230-2ef1-7be4-4dec-40d0d9f3b668.htm) | Gets the minimum elevation value on the profile. |
|  | [EndingStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef6fba35-5b67-ac4c-30fb-32c026dd16f8.htm) | Gets the profile ending station. |
|  | [Entities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3d606963-1c01-431e-b25e-0c92658ee95f.htm) | Gets the profile entities' collection. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsEditable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60f1abfb-7e4b-4a8b-ab36-4bf7984b473d.htm) | Gets the value indicates whether the Feature derived entity (Alignment,Profile,etc) is editable.  (Inherited from [Feature](Feature.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cbef1399-33d0-edb6-40a4-b25ba3272534.htm) | Gets the profile length. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93007179-5668-0e1d-b7e1-0b08923c5c74.htm) | Gets the profile offset. |
|  | [OffsetParameters](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/96944ff3-9039-552e-2f92-4a9dfe40e044.htm) | Gets an offset profile's parameters. |
|  | [Plinegen](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ea23ca4-57a4-55ee-a336-c763151a840e.htm) | Gets or sets the PLINEGEN setting for the profile. |
|  | [ProfileType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/073b3cf9-3991-99bf-4604-496c065f5262.htm) | Gets or sets the profile type. |
|  | [PVIs](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d5aff730-eb51-a2b4-95ae-f906be8f983c.htm) | Gets the points of vertical intersection for the profile. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StartingStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93167a1b-574f-80f0-d734-2875d4e3948a.htm) | Gets the profile starting station. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f1dea001-0ee1-a70b-afb7-8293f7ea854a.htm) | Sets the profile's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b69a552c-52e6-977e-1df4-390d1f716c7e.htm) | Sets the profile's style name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ef5d7ca-82e1-2c37-720a-442eedc81fab.htm) | Gets or sets the update mode of the profile. |
|  | [UseDesignCheckSet](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f1496f65-5bb7-922d-d837-846326b6aae7.htm) | Gets or sets whether the design check set is used. |
|  | [UseDesignCriteriaFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/99c3c5b9-3bfc-dcae-121e-48c0c5ca07a3.htm) | Gets or sets whether the design criteria file is used. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [CreateByLayout(String, ObjectId, ObjectId, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d77bd006-2e9c-581b-7a8f-21ee24aa1f26.htm) | Creates a profile of FG type. |
|  | [CreateByLayout(String, CivilDocument, String, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19a41fe7-56e0-deae-3335-6162003a0787.htm) | Creates a profile of FG type. |
|  | [CreateFromFeatureLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6ea8b44-4a49-be3a-037c-8549b664aab3.htm) | Creates a profile of EG type from a corridor feature line. |
|  | [CreateFromSurface(String, ObjectId, ObjectId, ObjectId, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8279b2b0-fde0-5381-184a-27d12a0a6eb0.htm) | Creates a profile of EG type from a surface. |
|  | [CreateFromSurface(String, CivilDocument, String, String, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8b6b2a-7012-c4a2-3b3d-08b0891085c4.htm) | Creates a profile of EG type from a surface. |
|  | [CreateFromSurface(String, ObjectId, ObjectId, ObjectId, ObjectId, ObjectId, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01afe6a9-6c97-630f-4ea0-c4221f7bd0b2.htm) | Creates a profile of EG type from a surface. |
|  | [CreateFromSurface(String, CivilDocument, String, String, String, String, String, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e6543714-9165-b67a-234b-05d4b90b3149.htm) | Creates a profile of EG type from a surface. |
|  | [CreateOffsetProfileBySlope(String, ObjectId, ObjectId, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/901478c5-2b25-a1be-f36d-d2c951f40042.htm) | Creates a profile of Offset type |
|  | [CreateOffsetProfileBySlope(String, String, String, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b3e65187-64d5-7ef6-6d46-bfdfbfca915f.htm) | Creates a profile of Offset type |
|  | [CreateStaticFGFromProfile(String, ObjectId, ObjectId, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7492bb1-f8dc-23cb-c4fd-9bab3e0770c5.htm) | Creates a new static FG profile from another profile. The profile inherits the originating profile's geometry, the update type is static. The new profile belongs to the same alignment of the originating profile. |
|  | [CreateStaticFGFromProfile(String, CivilDocument, String, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d00ffb94-46c1-bb52-68ff-eda9cf8f8c08.htm) | Creates a new static FG profile from another profile. The profile inherits the originating profile's geometry, the update type is static. The new profile belongs to the same alignment of the originating profile. |
|  | [ElevationAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55d4560c-0867-5e73-4d88-04fbac2d2b35.htm) | Gets the elevation at a specified station. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GradeAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f748473-9b36-a8df-7caf-8f039b32ca8d.htm) | Given a station, gets the instantaneous grade and the algebraic difference. |

## Remarks

A profile can record the elevation of the surface along an alignment.
Together, a profile and an alignment represent a 3D path. Such a path can form the
baseline of a Corridor.
A ProfileView is used to display one or more profiles for a horizontal alignment.
You can configure data bands and profile annotations in a ProfileView to make it clearer or more informative for the user.
In general, you do not directly edit a surface profile (existing ground profile). If you move the parent alignment or edit the surface,
the changes are reflected in the surface profile. By contrast, the layout profile is a fully designed object that you usually
edit in many ways, such as changing tangent grades, modifying curves, and adding or moving points of vertical intersection (PVI).

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
